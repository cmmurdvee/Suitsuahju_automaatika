import config
import pins
KEYS = ('upper','lower','meat1','meat2','ambient','humidity')

class Sensors:
    def __init__(self):
        self.sim = dict(upper=75.0,lower=70.0,meat1=30.0,meat2=32.0,ambient=20.0,humidity=50.0)
        self.values = dict((k,None) for k in KEYS)
        self.values['updated'] = -100
        self.found = []
        self.errors = []
        self.ds = None
        self.dht = None
        if config.SOURCE == 'hardware':
            from machine import Pin
            import onewire, ds18x20
            self.ds = ds18x20.DS18X20(onewire.OneWire(Pin(pins.TEMP)))
            if config.DHT_ENABLED:
                import dht
                self.dht = dht.DHT22(Pin(pins.DHT))

    def simulate(self, patch):
        if config.SOURCE != 'simulation':
            raise ValueError('Pärisandurite režiimis ei saa näite sisestada.')
        if not isinstance(patch,dict):
            raise ValueError('Vigane simulatsioon.')
        new = dict(self.sim)
        for key,value in patch.items():
            if key not in KEYS:
                raise ValueError('Tundmatu andur.')
            if value is not None:
                if isinstance(value,bool):
                    raise ValueError('Vigane näit.')
                try:
                    value = float(value)
                except (ValueError,TypeError):
                    raise ValueError('Vigane näit.')
                lo,hi = (0,100) if key=='humidity' else (-55,125)
                if not lo <= value <= hi:
                    raise ValueError('Anduri näit väljaspool piire.')
            new[key] = value
        self.sim = new

    async def sample(self, now_fn):
        import asyncio
        values = dict((k,None) for k in KEYS)
        errors = []
        if config.SOURCE == 'simulation':
            values.update(self.sim)
        else:
            import binascii
            self.found = []
            try:
                roms = self.ds.scan()
                self.found = [binascii.hexlify(r).decode() for r in roms]
                if len(set(r for r in config.SENSOR_ROMS.values() if r)) != len([r for r in config.SENSOR_ROMS.values() if r]):
                    raise ValueError('Sondide aadressides on duplikaat.')
                self.ds.convert_temp()
                await asyncio.sleep_ms(750)
                for key in ('upper','lower','meat1','meat2'):
                    address = config.SENSOR_ROMS.get(key,'').lower()
                    if not address or address not in self.found:
                        errors.append(key+': aadress määramata või sond puudub')
                        continue
                    try:
                        value = self.ds.read_temp(binascii.unhexlify(address))
                        if value is not None and -55 <= value <= 125:
                            values[key] = value
                    except Exception:
                        errors.append(key+': lugemisviga')
            except Exception as e:
                errors.append('1-Wire: '+str(e))
            if self.dht:
                try:
                    self.dht.measure()
                    t,h = self.dht.temperature(),self.dht.humidity()
                    if -40 <= t <= 80 and 0 <= h <= 100:
                        values['ambient'],values['humidity'] = t,h
                except Exception:
                    errors.append('AM2302 lugemisviga')
        values['updated'] = now_fn()
        self.values,self.errors = values,errors
