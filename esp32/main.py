import asyncio
import time
import config
import pins
import settings
from control import Controller
from sensors import Sensors
from actuators import Actuators
from display import Display
from trends import Trends
import web

class App:
    def __init__(self):
        if config.SOURCE not in ('simulation','hardware'):
            raise ValueError('SOURCE peab olema simulation või hardware.')
        self.settings,self.settings_warning = settings.load()
        self.sensors = Sensors()
        self.control = Controller((config.PARK_CHAMBER,config.PARK_BYPASS))
        self.actuators = Actuators()
        self.display = Display()
        self.trends = Trends()
        self.elapsed = 0.0
        self.previous = time.ticks_ms()

    def now(self):
        tick = time.ticks_ms()
        self.elapsed += time.ticks_diff(tick,self.previous)/1000
        self.previous = tick
        return self.elapsed

    def state(self):
        now = self.now()
        readings = dict(self.sensors.values)
        readings['age_seconds'] = round(max(0,now-readings['updated']),1)
        warnings = list(self.control.warnings)+self.sensors.errors
        if self.settings_warning:
            warnings.append(self.settings_warning)
        return {'version':'1.0.0','source':config.SOURCE,'status':self.control.status,
                'running':self.control.running,'sensors':readings,'settings':self.settings,
                'commands':dict(chamber=self.control.chamber,bypass=self.control.bypass,fan=self.control.fan,alarm=self.control.alarm),
                'physical_outputs':dict(servos=config.SOURCE=='hardware' and config.SERVOS_ENABLED,
                    fan=config.SOURCE=='hardware' and config.FAN_ENABLED,buzzer=config.SOURCE=='hardware' and config.BUZZER_ENABLED),
                'warnings':warnings,'roms':self.sensors.found,'pins':pins.FUNCTIONS,
                'display':self.display.description(),
                'trends':self.trends.state(self.settings,self.control.running,self.control.chamber)}

    def action(self,path,data):
        if path=='/api/settings':
            new = settings.validated(self.settings,data)
            settings.save(new)
            self.settings = new
            self.settings_warning = None
        elif path=='/api/simulation':
            self.sensors.simulate(data)
        elif path=='/api/start':
            self.control.start(self.sensors.values,self.now(),self.settings)
            self.trends = Trends()
        elif path=='/api/stop':
            self.control.stop()
        # Apply settings/start effects immediately, including overtemperature.
        self.control.tick(self.sensors.values,self.now(),self.settings)
        self.actuators.apply(self.control)

    async def sampling(self):
        while True:
            try:
                await self.sensors.sample(self.now)
                self.trends.sample(self.now(),self.sensors.values)
            except Exception as e:
                print('Andurid:',str(e))
            await asyncio.sleep(2)

    async def regulation(self):
        while True:
            self.control.tick(self.sensors.values,self.now(),self.settings)
            self.actuators.apply(self.control)
            await asyncio.sleep_ms(250)

    async def screen(self):
        count=0
        while True:
            self.display.poll_touch()
            if count%4==0:
                self.display.update(self.state())
            count+=1
            await asyncio.sleep_ms(250)

def access_point():
    import network
    try:
        network.WLAN(network.WLAN.IF_STA).active(False)
        ap = network.WLAN(network.WLAN.IF_AP)
    except AttributeError:
        network.WLAN(network.STA_IF).active(False)
        ap = network.WLAN(network.AP_IF)
    if not 8 <= len(config.AP_PASSWORD) <= 63:
        raise ValueError('Wi-Fi parool peab olema 8–63 märki.')
    ap.active(True)
    try:
        ap.config(ssid=config.AP_SSID,key=config.AP_PASSWORD,security=3)
    except (ValueError,TypeError):
        ap.config(essid=config.AP_SSID,password=config.AP_PASSWORD,authmode=3)
    ap.ifconfig((config.AP_IP,'255.255.255.0',config.AP_IP,config.AP_IP))
    print('Wi-Fi:',config.AP_SSID,'| http://'+config.AP_IP)
    return ap

async def run(app):
    await app.sensors.sample(app.now)
    await asyncio.gather(app.sampling(),app.regulation(),app.screen(),web.serve(app))

if __name__=='__main__':
    app = None
    try:
        ap = access_point()
        app = App()
        asyncio.run(run(app))
    finally:
        if app:
            app.actuators.shutdown()
        asyncio.new_event_loop()
