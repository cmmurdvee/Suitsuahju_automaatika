"""PC-only optional preview. Uses the same UI, controller and web server, no GPIO."""
import asyncio,time,os,sys
from pathlib import Path
root=Path(__file__).resolve().parent/'esp32'
sys.path.insert(0,str(root));os.chdir(root)
time.ticks_ms=lambda:int(time.monotonic()*1000)
time.ticks_diff=lambda a,b:a-b
asyncio.sleep_ms=lambda ms:asyncio.sleep(ms/1000)
import config
config.SOURCE='simulation'
config.DISPLAY_ENABLED=False
config.SERVOS_ENABLED=False
config.FAN_ENABLED=False
config.BUZZER_ENABLED=False
from main import App
import web
async def run():
    app=App()
    await app.sensors.sample(app.now)
    print('PC eelvaade: http://127.0.0.1:8080 (simulatsioon, GPIO puudub)')
    await asyncio.gather(app.sampling(),app.regulation(),app.screen(),web.serve(app,8080))
asyncio.run(run())
