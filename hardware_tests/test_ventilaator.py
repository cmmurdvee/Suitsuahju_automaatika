from machine import Pin
import time

output = Pin(32, Pin.OUT, value=0)
try:
    time.sleep(1)
    for i in range(3):
        print('ventilaator SEES', i + 1)
        output.value(1)
        time.sleep(3)
        output.value(0)
        print('ventilaator VALJAS')
        time.sleep(3)
finally:
    output.value(0)
print('Katse loppenud. Pohiprogrammi jaoks EN/RESET.')
