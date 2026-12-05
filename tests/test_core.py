import sys,unittest,tempfile,os,asyncio,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'esp32'))
import settings,config
from unittest.mock import patch
from control import Controller
from sensors import Sensors
from actuators import Actuators

class Core(unittest.TestCase):
    def setUp(self):
        mock=patch.multiple(config,SOURCE='simulation',DISPLAY_ENABLED=False)
        mock.start();self.addCleanup(mock.stop)
        self.s=dict(settings.DEFAULTS)
        self.r=dict(upper=70.,lower=70.,meat1=30.,meat2=30.,ambient=20.,humidity=50.,updated=0.)
        self.c=Controller()
    def test_cold_opens_in_timed_steps(self):
        self.c.start(self.r,0,self.s);self.c.tick(self.r,0,self.s)
        self.assertEqual((self.c.chamber,self.c.bypass),(5,95))
        self.c.tick(self.r,1,self.s);self.assertEqual(self.c.chamber,5)
        self.c.tick(self.r,5,self.s);self.assertEqual(self.c.chamber,10)
    def test_hot_reverses(self):
        self.c.chamber,self.c.bypass=50,50
        self.r.update(upper=90.,lower=90.)
        self.c.start(self.r,0,self.s);self.c.tick(self.r,0,self.s)
        self.assertEqual((self.c.chamber,self.c.bypass),(45,55))
    def test_missing_sensor_latches_fault(self):
        self.c.start(self.r,0,self.s);self.r['upper']=None;self.c.tick(self.r,1,self.s)
        self.assertFalse(self.c.running);self.assertTrue(self.c.alarm)
        self.r['upper']=70;self.c.tick(self.r,2,self.s);self.assertFalse(self.c.running)
        self.c.start(self.r,2,self.s);self.assertTrue(self.c.running)
    def test_old_sensor_cannot_start(self):
        with self.assertRaises(ValueError):self.c.start(self.r,9,self.s)
    def test_overtemp_uses_hottest_probe_not_average(self):
        self.c.start(self.r,0,self.s);self.r.update(upper=111.,lower=40.)
        self.c.tick(self.r,1,self.s);self.assertFalse(self.c.running)
        with self.assertRaises(ValueError):self.c.start(self.r,1,self.s)
    def test_hysteresis_holds_and_fan_uses_spread(self):
        self.r.update(upper=83.,lower=77.)
        self.c.start(self.r,0,self.s);self.c.tick(self.r,0,self.s)
        self.assertEqual(self.c.chamber,0);self.assertTrue(self.c.fan)
    def test_stop_and_restart_never_restore_running(self):
        self.c.start(self.r,0,self.s);self.c.stop()
        self.assertFalse(self.c.running);self.assertFalse(Controller().running)
    def test_settings_validation_and_save(self):
        for patch in ({'target':float('nan')},{'target':True},{'target':110},{'target':100,'max_temp':90},{'pins':5}):
            with self.assertRaises(ValueError):settings.validated(self.s,patch)
        with tempfile.TemporaryDirectory() as d:
            p=os.path.join(d,'settings.json');new=settings.validated(self.s,{'target':85})
            settings.save(new,p);loaded,warning=settings.load(p)
            self.assertEqual(loaded['target'],85);self.assertIsNone(warning)
            with open(p,'w') as f:f.write('{bad')
            loaded,warning=settings.load(p);self.assertIsNotNone(warning)
    def test_simulation_and_default_output_lock(self):
        self.assertEqual(config.SOURCE,'simulation')
        a=Actuators();self.assertEqual(a.servos,[]);self.assertIsNone(a.fan)
        sensors=Sensors()
        sensors.simulate({'upper':None});asyncio.run(sensors.sample(lambda:1))
        self.assertIsNone(sensors.values['upper'])
        previous=dict(sensors.sim)
        with self.assertRaises(ValueError):sensors.simulate({'lower':60,'humidity':101})
        self.assertEqual(sensors.sim,previous)

class HTTP(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        mock=patch.multiple(config,SOURCE='simulation',DISPLAY_ENABLED=False)
        mock.start();self.addCleanup(mock.stop)
        time.ticks_ms=lambda:int(time.monotonic()*1000);time.ticks_diff=lambda a,b:a-b
        from main import App
        from web import Web
        self.old_cwd=os.getcwd()
        os.chdir(Path(__file__).resolve().parents[1]/'esp32')
        self.app=App();await self.app.sensors.sample(self.app.now)
        self.web=Web(self.app)
        self.server=await asyncio.start_server(self.web.handle,'127.0.0.1',0)
        self.port=self.server.sockets[0].getsockname()[1]
    async def asyncTearDown(self):
        self.server.close();await self.server.wait_closed()
        os.chdir(self.old_cwd)
    async def request(self,method,path,body=None,allowed=True):
        import json
        r,w=await asyncio.open_connection('127.0.0.1',self.port)
        raw=json.dumps(body).encode() if body is not None else b''
        headers='Content-Type: application/json\r\n'+('X-Smoker: 1\r\n' if allowed else '')
        w.write(('%s %s HTTP/1.1\r\nHost: localhost\r\n%sContent-Length: %d\r\n\r\n'%(method,path,headers,len(raw))).encode()+raw)
        await w.drain();reply=await r.read();w.close();await w.wait_closed()
        return reply
    async def test_dashboard_state_and_request_guards(self):
        response=await self.request('GET','/api/state')
        self.assertIn(b'200 OK',response);self.assertIn(b'simulation',response)
        self.assertIn(b'403 Forbidden',await self.request('POST','/api/start',{},False))
        self.assertIn(b'400 Bad Request',await self.request('POST','/api/settings',{'target':999}))
        self.assertIn(b'404 Not Found',await self.request('GET','/../config.py'))
    async def test_serves_complete_offline_dashboard(self):
        response=await self.request('GET','/')
        header,body=response.split(b'\r\n\r\n',1)
        self.assertIn(b'200 OK',header)
        length=int(next(x for x in header.split(b'\r\n') if x.startswith(b'Content-Length:')).split(b':')[1])
        self.assertEqual(length,len(body))
        self.assertIn('SIMULATSIOON',body.decode())
        self.assertNotIn(b'<script src=',body)

    async def test_api_start_and_sensor_failure(self):
        self.assertIn(b'200 OK',await self.request('POST','/api/start',{}))
        self.assertTrue(self.app.control.running)
        await self.request('POST','/api/simulation',{'upper':None})
        await self.app.sensors.sample(self.app.now)
        self.app.control.tick(self.app.sensors.values,self.app.now(),self.app.settings)
        self.assertFalse(self.app.control.running)
        self.assertIn(b'400 Bad Request',await self.request('POST','/api/start',{}))

if __name__=='__main__':unittest.main()
