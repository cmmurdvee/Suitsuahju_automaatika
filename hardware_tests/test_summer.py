from machine import Pin
import time

output = Pin(13, Pin.OUT, value=0)
try:
    time.sleep(1)
    for i in range(3):
        print('summer SEES', i + 1)
        output.value(1)
        time.sleep(0.2)
        output.value(0)
        print('summer VALJAS')
        time.sleep(0.5)
finally:
    output.value(0)
print('Katse loppenud. Pohiprogrammi jaoks EN/RESET.')
