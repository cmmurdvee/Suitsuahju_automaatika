# Change these only in this file, then restart the ESP32.
# Hardware configuration. Outputs enabled; servos park at startup.
SOURCE = 'hardware'  # 'simulation' or 'hardware'; cannot be changed from web UI
AP_SSID = 'Suitsuahi-DEMO'
AP_PASSWORD = 'Suitsuahi2026'  # change before use; at least 8 characters
AP_IP = '192.168.4.1'

# Assign real ROM addresses after scanning. Never auto-assign by scan order.
SENSOR_ROMS = {
    'upper': '28ffc164801705e6',
    'lower': '28ed697706000060',
    'meat1': '28408c76060000f1',
    'meat2': '28e6b577060000e7',
}
DHT_ENABLED = True  # only has effect with SOURCE='hardware'

# Output enables.
SERVOS_ENABLED = True
FAN_ENABLED = True
BUZZER_ENABLED = True
# Percent means commanded opening, not measured shaft position.
SERVO_CHAMBER_US = (900, 1900)
SERVO_BYPASS_US = (850, 1900)
# Park: chamber closed, bypass open.
PARK_CHAMBER = 0
PARK_BYPASS = 100
FAN_ACTIVE_HIGH = True
BUZZER_ACTIVE_HIGH = True  # supports an active buzzer via suitable driver/module
# GPIO32 drives an NPN transistor: HIGH = fan ON; no relay in this demo.

# Display configuration.
# Supported adapter: ILI9341 display and XPT2046 resistive touch. Other ICs need another driver.
DISPLAY_ENABLED = True
TOUCH_ENABLED = True
DISPLAY_ROTATION = 90  # 90 or 270; both 320 x 240
