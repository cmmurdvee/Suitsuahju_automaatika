import config
import pins

class Actuators:
    def __init__(self):
        self.servos = []
        self.fan = None
        self.buzzer = None
        self.last = None
        if config.SOURCE != 'hardware':
            return
        from machine import Pin,PWM
        if config.SERVOS_ENABLED:
            for gpio in (pins.SERVO_CHAMBER,pins.SERVO_BYPASS):
                self.servos.append(PWM(Pin(gpio),freq=50,duty_u16=0))
        if config.FAN_ENABLED:
            self.fan = Pin(pins.FAN,Pin.OUT,value=0 if config.FAN_ACTIVE_HIGH else 1)
        if config.BUZZER_ENABLED:
            self.buzzer = Pin(pins.BUZZER,Pin.OUT,value=0 if config.BUZZER_ACTIVE_HIGH else 1)

    def apply(self, control):
        cmd = (control.chamber,control.bypass,control.fan,control.alarm)
        if cmd == self.last:
            return
        self.last = cmd
        for pwm,percent,limits in zip(self.servos,cmd[:2],(config.SERVO_CHAMBER_US,config.SERVO_BYPASS_US)):
            lo,hi = limits
            us = int(lo+(hi-lo)*max(0,min(100,percent))/100)
            pwm.duty_ns(us*1000)
        if self.fan:
            self.fan.value(int(control.fan == config.FAN_ACTIVE_HIGH))
        if self.buzzer:
            self.buzzer.value(int(control.alarm == config.BUZZER_ACTIVE_HIGH))

    def shutdown(self):
        for pwm in self.servos:
            pwm.deinit()
        if self.fan:
            self.fan.value(0 if config.FAN_ACTIVE_HIGH else 1)
        if self.buzzer:
            self.buzzer.value(0 if config.BUZZER_ACTIVE_HIGH else 1)
