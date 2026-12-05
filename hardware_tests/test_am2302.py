from machine import Pin
import dht
import time

sensor = dht.DHT22(Pin(22))
time.sleep(2)
for i in range(10):
    try:
        sensor.measure()
        print('Temperatuur: %.1f C | Niiskus: %.1f %%' % (sensor.temperature(), sensor.humidity()))
    except OSError as error:
        print('Lugemise viga:', error)
    time.sleep(3)
print('Katse loppenud. Pohiprogrammi jaoks EN/RESET.')
