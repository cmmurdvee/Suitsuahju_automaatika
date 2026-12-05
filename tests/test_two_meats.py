import sys,unittest,tempfile,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'esp32'))
import settings
from control import Controller
from trends import Trends
class TwoMeats(unittest.TestCase):
 def test_old_settings_migrate_without_losing_chamber(self):
  old=dict(target=85,meat_target=69,food='Sealiha',quantity_kg=2)
  with tempfile.TemporaryDirectory() as d:
   p=d+'/settings.json';Path(p).write_text(json.dumps(old));s,w=settings.load(p)
  self.assertIsNone(w);self.assertEqual((s['target'],s['meat1_target'],s['meat2_target']),(85,69,69))
  self.assertEqual((s['food1'],s['quantity1_kg']),(old['food'],2))
 def test_names_quantities_targets_roundtrip(self):
  patch=dict(food1='Sealiha',food2='Kana',quantity1_kg=2,quantity2_kg=.8,meat1_target=68,meat2_target=75)
  s=settings.validated(settings.DEFAULTS,patch)
  with tempfile.TemporaryDirectory() as d:
   p=d+'/s.json';settings.save(s,p);loaded,_=settings.load(p)
  for k,v in patch.items():self.assertEqual(loaded[k],v)
 def test_one_target_never_changes_other(self):
  s=settings.validated(settings.DEFAULTS,{'meat1_target':65})
  self.assertEqual(s['meat2_target'],72)
  with self.assertRaises(ValueError):settings.validated(s,{'meat2_target':200})
 def test_alarm_uses_each_individual_target(self):
  s=settings.validated(settings.DEFAULTS,{'meat1_target':65,'meat2_target':80})
  r=dict(upper=70.,lower=70.,meat1=70.,meat2=70.,ambient=20.,humidity=50.,updated=0)
  c=Controller();c.start(r,0,s);c.tick(r,0,s)
  self.assertTrue(c.alarm);self.assertIn('Liha 1 sihttemperatuur saavutatud.',c.warnings)
  self.assertNotIn('Liha 2 sihttemperatuur saavutatud.',c.warnings)
  r.update(meat1=60.,meat2=82.);c.tick(r,1,s)
  self.assertNotIn('Liha 1 sihttemperatuur saavutatud.',c.warnings)
  self.assertIn('Liha 2 sihttemperatuur saavutatud.',c.warnings)
 def test_forecast_uses_both_targets(self):
  s=settings.validated(settings.DEFAULTS,{'meat1_target':65,'meat2_target':80})
  t=Trends()
  for i in range(11):t.sample(i*60,dict(upper=70,lower=70,meat1=30+i,meat2=30+i,updated=i*60))
  self.assertEqual(t.state(s,True,100)['meat_minutes'],[25,40])
 def test_mixed_old_new_fields_keep_new_values(self):
  s=settings.validated(settings.DEFAULTS,{'meat_target':70,'meat1_target':62,'meat2_target':78})
  with tempfile.TemporaryDirectory() as d:
   p=d+'/settings.json';settings.save(s,p);s,_=settings.load(p)
  self.assertEqual((s['meat1_target'],s['meat2_target']),(62,78))
if __name__=='__main__':unittest.main()
