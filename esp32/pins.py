# Values passed to machine.Pin are GPIO numbers, NOT terminal strip numbers.
TERMINAL_GPIO = {3:15,4:2,5:4,6:16,7:17,8:5,9:18,10:19,11:21,12:3,13:1,
                14:22,15:23,18:13,19:12,20:14,21:27,22:26,23:25,24:33,25:32,
                26:35,27:34,28:39,29:36}
TERMINAL_POWER = {1:'3V3',2:'GND',16:'VIN / +5V',17:'GND',30:'EN'}
TEMP = TERMINAL_GPIO[11]
DHT = TERMINAL_GPIO[14]
SERVO_CHAMBER = TERMINAL_GPIO[6]
SERVO_BYPASS = TERMINAL_GPIO[7]
FAN = TERMINAL_GPIO[25]
BUZZER = TERMINAL_GPIO[18]
TFT = dict(sck=18,mosi=23,miso=19,cs=27,dc=26,rst=25,touch_cs=33)
FUNCTIONS = [('Sondide DATA',11,TEMP),('AM2302 DATA',14,DHT),
 ('Kambri servo',6,SERVO_CHAMBER),('Möödaviigu servo',7,SERVO_BYPASS),
 ('Ventilaatori transistori juhtimine',25,FAN),('Summeri draiver',18,BUZZER),
 ('SPI kell',9,18),('SPI MOSI',15,23),('SPI MISO',10,19),
 ('Ekraani CS',21,27),('Ekraani DC',22,26),('Ekraani RESET',23,25),('Puute CS',24,33)]
