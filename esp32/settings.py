import json
import os
DEFAULTS = {'target':80.0, 'meat_target':72.0, 'max_temp':110.0,
            'hysteresis':2.0, 'step_seconds':5, 'step_percent':5,
            'fan_delta':5.0, 'food':'', 'quantity_kg':1.0,
            'meat1_target':72.0, 'food1':'', 'quantity1_kg':1.0,
            'meat2_target':72.0, 'food2':'', 'quantity2_kg':1.0}
RANGES = {'target':(25,105),'meat_target':(20,95),'max_temp':(35,120),
          'hysteresis':(.5,10),'step_seconds':(1,120),'step_percent':(1,20),
          'fan_delta':(1,30),'quantity_kg':(.1,100),
          'meat1_target':(20,95),'meat2_target':(20,95),
          'quantity1_kg':(.1,100),'quantity2_kg':(.1,100)}

def validated(current, patch):
    if not isinstance(patch, dict):
        raise ValueError('Seaded peavad olema objekt.')
    result = dict(DEFAULTS)
    result.update(current)
    for i in (1,2):
        key='meat%d_target'%i
        if key not in current:result[key]=current.get('meat_target',72.0)
    if 'food1' not in current:result['food1']=current.get('food','')
    if 'quantity1_kg' not in current:result['quantity1_kg']=current.get('quantity_kg',1.0)
    # Old saved files keep working; a new field always takes precedence.
    patch=dict(patch)
    if 'meat_target' in patch:
        for i in (1,2):
            patch.setdefault('meat%d_target'%i,patch['meat_target'])
    if 'food' in patch:patch.setdefault('food1',patch['food'])
    if 'quantity_kg' in patch:patch.setdefault('quantity1_kg',patch['quantity_kg'])
    for key,value in patch.items():
        if key in ('food','food1','food2'):
            if not isinstance(value,str) or len(value)>60:
                raise ValueError('Liha nimetus: kuni 60 märki.')
            result[key] = value
        elif key in RANGES:
            if isinstance(value,bool):
                raise ValueError('Vigane arv: '+key)
            try:
                value = float(value)
            except (ValueError,TypeError):
                raise ValueError('Vigane arv: '+key)
            low,high = RANGES[key]
            if not low <= value <= high:
                raise ValueError('Väljaspool lubatud piire: '+key)
            result[key] = int(value) if key in ('step_seconds','step_percent') else value
        else:
            raise ValueError('Tundmatu seadistus: '+str(key))
    if result['target'] + result['hysteresis'] >= result['max_temp']:
        raise ValueError('Ületemperatuuri piir peab olema sihist ja hüstereesist kõrgem.')
    return result

def load(path='settings.json'):
    try:
        with open(path) as f:
            return validated(DEFAULTS,json.load(f)), None
    except OSError:
        return dict(DEFAULTS), None
    except (ValueError,TypeError) as e:
        return dict(DEFAULTS), 'Seadistusfail vigane; kasutusel vaikeseaded.'

def save(data,path='settings.json'):
    data = validated(DEFAULTS,data)
    temp = path+'.tmp'
    with open(temp,'w') as f:
        json.dump(data,f)
        f.flush()
    os.rename(temp,path)
