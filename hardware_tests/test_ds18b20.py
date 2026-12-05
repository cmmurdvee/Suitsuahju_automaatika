from machine import Pin
import onewire, ds18x20, binascii, time
import config

sensor = ds18x20.DS18X20(onewire.OneWire(Pin(21)))
roms = sensor.scan()
print('Leitud andureid:', len(roms))
for i in range(5):
    sensor.convert_temp()
    time.sleep_ms(750)
    for rom in roms:
        address = binascii.hexlify(rom).decode()
        name = next((k for k, v in config.SENSOR_ROMS.items() if v == address), 'TUNDMATU')
        try:
            print(name, address, sensor.read_temp(rom), 'C')
        except Exception as error:
            print(address, error)
    time.sleep(2)
