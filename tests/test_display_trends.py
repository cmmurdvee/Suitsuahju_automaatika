import sys,unittest,time
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'esp32'))
import config,settings
from display import Display
from trends import Trends
from tft_driver import TFT

class FakePin:
    def __init__(self):self.current=1
    def value(self,v=None):
        if v is not None:self.current=v
        return self.current
class FakeSPI:
    def __init__(self):self.writes=[];self.rate=None;self.fail=False
    def write(self,b):
        if self.fail:raise OSError('SPI test error')
        self.writes.append(bytes(b))
    def init(self,**kwargs):self.rate=kwargs['baudrate']
    def write_readinto(self,tx,rx):
        val={0xb0:500,0xd0:2000,0x90:2000}[tx[0]]<<3
        rx[:]=bytes([0,val>>8,val&255])

class DisplayTests(unittest.TestCase):
    def setUp(self):
        mock=patch.object(config,'DISPLAY_ENABLED',False)
        mock.start();self.addCleanup(mock.stop)
    def test_default_does_not_initialize_machine(self):
        self.assertFalse(config.DISPLAY_ENABLED)
        self.assertIsNone(Display().tft)
    def test_spi_window_and_release_on_error_and_touch_restore(self):
        spi=FakeSPI();cs=FakePin();tc=FakePin()
        with patch.object(time,'sleep_ms',lambda ms:None,create=True):
            t=TFT(spi,cs,FakePin(),FakePin(),tc)
        self.assertIn(b'\x28',spi.writes)
        spi.writes.clear();t.fill_rect(0,0,2,2,0xf800)
        self.assertEqual(spi.writes[-2:],[b'\xf8\x00'*2]*2)
        self.assertTrue(t.touched());self.assertEqual(spi.rate,20000000)
        self.assertEqual((cs.value(),tc.value()),(1,1))
        spi.fail=True
        with self.assertRaises(OSError):t.command(0x29)
        self.assertEqual(cs.value(),1)
    def test_touch_cycles_once_per_press_and_all_pages_render(self):
        class FakeTFT:
            touched=lambda self:True
            fill_rect=lambda self,*a:None
            text=lambda self,*a:None
        d=Display();d.tft=FakeTFT()
        d.poll_touch();d.poll_touch();self.assertEqual(d.page,1)
        state={'sensors':dict(upper=70.,lower=71.,meat1=32.,meat2=None,ambient=20.,humidity=50.),
               'settings':settings.DEFAULTS,'commands':dict(chamber=5,bypass=95,fan=False,alarm=False),
               'status':'PEATATUD','source':'simulation','warnings':[],'trends':{'heat_warning':None}}
        for page in range(3):d.page=page;d.update(state);self.assertIsNotNone(d.tft)

class TrendTests(unittest.TestCase):
    def fill(self,n=11):
        tr=Trends()
        for i in range(n):tr.sample(i*60,dict(upper=75-i*.3,lower=75-i*.3,meat1=30+i,meat2=30+i,updated=i*60))
        return tr
    def test_forecast_requires_duration_and_running(self):
        tr=self.fill(5);self.assertEqual(tr.state(settings.DEFAULTS,True,100)['meat_minutes'],[None,None])
        tr=self.fill();self.assertEqual(tr.state(settings.DEFAULTS,True,100)['meat_minutes'],[32,32])
        self.assertEqual(tr.state(settings.DEFAULTS,False,100)['meat_minutes'],[None,None])
    def test_missing_reading_breaks_forecast_and_history_bounded(self):
        tr=self.fill();tr.points[5][3]=None
        self.assertIsNone(tr.state(settings.DEFAULTS,True,100)['meat_minutes'][0])
        self.assertEqual(len(self.fill(100).points),60)
    def test_heat_warning_is_advisory_and_needs_conditions(self):
        tr=self.fill();self.assertTrue(tr.state(settings.DEFAULTS,True,100)['heat_warning'])
        self.assertIsNone(tr.state(settings.DEFAULTS,True,90)['heat_warning'])
        self.assertIsNone(tr.state(settings.DEFAULTS,False,100)['heat_warning'])
if __name__=='__main__':unittest.main()
