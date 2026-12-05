# Pure control logic; also testable on a PC. No hardware imports.
class Controller:
    def __init__(self, park=(0,100)):
        self.running = False
        self.fault = None
        self.chamber, self.bypass = park
        self.park = park
        self.fan = False
        self.alarm = False
        self.last_step = -100000
        self.warnings = []
        self.status = 'PEATATUD'

    def stop(self):
        self.running = False
        self.chamber,self.bypass = self.park
        self.fan = False
        self.alarm = bool(self.fault)
        self.status = 'VIGA' if self.fault else 'PEATATUD'

    def fault_stop(self, message):
        self.fault = message
        self.stop()

    def start(self, sensors, now, settings):
        if not self.valid_chamber(sensors,now):
            raise ValueError('Mõlemad kambriandurid peavad andma värske näidu.')
        if max(sensors['upper'],sensors['lower']) >= settings['max_temp']:
            raise ValueError('Ületemperatuur: käivitamine keelatud.')
        self.fault = None
        self.running = True
        self.alarm = False
        self.last_step = now-settings['step_seconds']

    def valid_chamber(self, readings, now):
        for key in ('upper','lower'):
            value = readings.get(key)
            if not isinstance(value,(int,float)) or not -55 <= value <= 125:
                return False
        stamp = readings.get('updated')
        return isinstance(stamp,(int,float)) and 0 <= now-stamp <= 8

    def tick(self, readings, now, settings):
        self.warnings = []
        self.alarm = False
        if not self.valid_chamber(readings,now):
            self.warnings.append('Kambriandur puudub või näit on aegunud.')
            if self.running:
                self.fault_stop(self.warnings[-1])
        elif max(readings['upper'],readings['lower']) >= settings['max_temp']:
            self.fault_stop('Kambri ületemperatuur.')
        if self.fault:
            self.warnings.append(self.fault)
            self.alarm = True
        for key in ('meat1','meat2'):
            value = readings.get(key)
            if value is None:
                self.warnings.append('Lihasond puudub: Liha '+key[-1])
            elif value >= settings.get(key+'_target',settings['meat_target']):
                self.warnings.append('Liha '+key[-1]+' sihttemperatuur saavutatud.')
                if self.running:
                    self.alarm = True
        if readings.get('ambient') is None or readings.get('humidity') is None:
            self.warnings.append('Välisanduri näit puudub.')
        if not self.running:
            self.stop()
            return
        mean = (readings['upper']+readings['lower'])/2
        self.fan = abs(readings['upper']-readings['lower']) >= settings['fan_delta']
        if now-self.last_step >= settings['step_seconds']:
            step = settings['step_percent']
            if mean < settings['target']-settings['hysteresis']:
                self.chamber = min(100,self.chamber+step)
                self.bypass = max(0,self.bypass-step)
            elif mean > settings['target']+settings['hysteresis']:
                self.chamber = max(0,self.chamber-step)
                self.bypass = min(100,self.bypass+step)
            self.last_step = now
        self.status = 'TÖÖTAB'
