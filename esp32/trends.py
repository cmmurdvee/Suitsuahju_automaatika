"""Bounded RAM history and indicative linear forecasts; never controls outputs."""
class Trends:
    def __init__(self):
        self.points=[]
    def sample(self, now, readings):
        if self.points and now-self.points[-1][0]<60:return
        fresh=now-readings['updated']<8
        values=[readings.get(k) if fresh else None for k in ('upper','lower','meat1','meat2')]
        self.points.append([round(now)] + values)
        if len(self.points)>60:self.points.pop(0)
    def state(self, settings, running, chamber):
        window=self.points[-11:]
        duration=(window[-1][0]-window[0][0])/60 if len(window)>1 else 0
        estimates=[]
        for col in (3,4):
            target=settings.get('meat%d_target'%(col-2),settings['meat_target'])
            value=window[-1][col] if window else None
            if value is not None and value>=target:
                estimates.append(0);continue
            if not running or duration<5 or any(p[col] is None for p in window):
                estimates.append(None);continue
            rate=(window[-1][col]-window[0][col])/duration
            minutes=(target-value)/rate if rate>0.02 else None
            estimates.append(round(minutes) if minutes is not None and 0<=minutes<=1440 else None)
        warning=None
        if running and duration>=10 and chamber>=95 and all(p[1] is not None and p[2] is not None for p in window):
            first=(window[0][1]+window[0][2])/2
            last=(window[-1][1]+window[-1][2])/2
            if last<settings['target']-5 and last<first-2:
                warning='Soojus langeb avatud siibriga: kontrolli kütust ja õhuvoolu.'
        return {'history':self.points,'meat_minutes':estimates,'heat_warning':warning}
