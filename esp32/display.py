import config
class Display:
    def __init__(self):
        self.tft=None;self.error=None;self.page=0;self.down=False
        if not config.DISPLAY_ENABLED:return
        try:
            from machine import Pin,SPI
            import pins
            from tft_driver import TFT
            cs=Pin(pins.TFT['cs'],Pin.OUT,value=1)
            tc=Pin(pins.TFT['touch_cs'],Pin.OUT,value=1)
            spi=SPI(2,baudrate=20000000,polarity=0,phase=0,
                    sck=Pin(pins.TFT['sck']),mosi=Pin(pins.TFT['mosi']),miso=Pin(pins.TFT['miso']))
            self.tft=TFT(spi,cs,Pin(pins.TFT['dc'],Pin.OUT),Pin(pins.TFT['rst'],Pin.OUT),tc,config.DISPLAY_ROTATION)
        except Exception as e:self.error=str(e);print('Ekraan:',self.error)
    def description(self):
        if self.error:return 'Ekraani viga: '+self.error
        return 'ILI9341 landscape / puutega lehevahetus' if self.tft else 'Ekraan keelatud: luba config.py failis pärast toite kontrolli'
    def poll_touch(self):
        if self.tft and config.TOUCH_ENABLED:
            try:
                down=self.tft.touched()
                if down and not self.down:self.page=(self.page+1)%3
                self.down=down
            except Exception as e:self.error=str(e)
    def update(self,state):
        if not self.tft:return
        try:self.render(state)
        except Exception as e:
            self.error=str(e);self.tft=None;print('Ekraan peatatud:',self.error)
    def render(self,st):
        t=self.tft;r=st['sensors'];cmd=st['commands'];sett=st['settings'];bg=0x1082;orange=0xfd20
        t.fill_rect(0,0,320,240,bg)
        t.text('SUITSUAHI  '+('DEMO' if st['source']=='simulation' else 'ANDURID'),8,8,orange,bg,2)
        t.text(st['status'],8,33,0xffff,bg)
        def val(key,unit=' C'):
            v=r.get(key);return '--' if v is None else '%.1f%s'%(v,unit)
        if self.page==0:
            mean=(r['upper']+r['lower'])/2 if r['upper'] is not None and r['lower'] is not None else None
            t.text('KAMBER '+('--' if mean is None else '%.1f C'%mean),8,56,0xffff,bg,2)
            t.text('Siht %.1f C'%sett['target'],8,82,orange,bg,2)
            lines=['Ulemine: '+val('upper'),'Alumine: '+val('lower'),
                   'Liha 1: '+val('meat1')+' / %.1f C'%sett.get('meat1_target',sett['meat_target']),
                   'Liha 2: '+val('meat2')+' / %.1f C'%sett.get('meat2_target',sett['meat_target'])]
        elif self.page==1:
            lines=['Valisohk: '+val('ambient'),'Niiskus: '+val('humidity',' %'),
                   'Ventilaator: '+('SEES' if cmd['fan'] else 'VALJAS'),
                   'Kambri siiber: %s %%'%cmd['chamber'],'Moodaviik: %s %%'%cmd['bypass'],
                   'Summer: '+('HOIATUS' if cmd['alarm'] else 'vaikne'),
                   'Asendid on juhtimiskasud.']
        else:
            lines=['Wi-Fi: '+config.AP_SSID,'Aadress:',config.AP_IP,
                   'Parool: '+config.AP_PASSWORD,'Seadista telefoni brauseris.',
                   'Ekraan 320 x 240 / landscape']
        start=110 if self.page==0 else 60
        for i,line in enumerate(lines):t.text(line,8,start+i*16,0xffff,bg)
        warning=st['warnings'][0] if st['warnings'] else (st['trends']['heat_warning'] or 'Hoiatusi pole')
        t.text(warning,8,207,orange,bg)
        t.text('Puuduta: jargmine leht  %d/3'%(self.page+1),8,225,0x9cf3,bg)
