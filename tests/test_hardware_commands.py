"""Check real release configuration using fake GPIO/PWM, without driving hardware."""
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'esp32'))
import config
from actuators import Actuators


class FakePin:
    OUT = 1

    def __init__(self, gpio, mode=None, value=0):
        self.gpio, self.current = gpio, value

    def value(self, value=None):
        if value is not None:
            self.current = value
        return self.current


class FakePWM:
    def __init__(self, pin, freq, duty_u16):
        self.pin, self.freq, self.pulse = pin, freq, 0
        self.closed = False

    def duty_ns(self, value):
        self.pulse = value

    def deinit(self):
        self.closed = True


class HardwareCommands(unittest.TestCase):
    def setUp(self):
        driver = patch.dict(sys.modules, {'machine': SimpleNamespace(Pin=FakePin, PWM=FakePWM)})
        driver.start()
        self.addCleanup(driver.stop)
        self.act = Actuators()

    def command(self, chamber, bypass, fan=False, alarm=False):
        self.act.apply(SimpleNamespace(chamber=chamber, bypass=bypass, fan=fan, alarm=alarm))

    def test_release_has_verified_sensor_map_and_outputs(self):
        self.assertEqual(config.SOURCE, 'hardware')
        self.assertEqual(config.SENSOR_ROMS, {
            'upper': '28ffc164801705e6', 'lower': '28ed697706000060',
            'meat1': '28408c76060000f1', 'meat2': '28e6b577060000e7'})
        self.assertTrue(config.DHT_ENABLED and config.DISPLAY_ENABLED)
        self.assertEqual([p.pin.gpio for p in self.act.servos], [16, 17])
        self.assertEqual((self.act.fan.gpio, self.act.buzzer.gpio), (32, 13))

    def test_servo_park_and_open_use_calibrated_pulses(self):
        self.command(config.PARK_CHAMBER, config.PARK_BYPASS)
        self.assertEqual([p.pulse for p in self.act.servos], [900000, 1900000])
        self.command(100, 0)
        self.assertEqual([p.pulse for p in self.act.servos], [1900000, 850000])
        self.assertTrue(all(p.freq == 50 for p in self.act.servos))

    def test_fan_and_buzzer_high_means_on_and_shutdown_is_off(self):
        self.command(0, 100, fan=True, alarm=True)
        self.assertEqual((self.act.fan.value(), self.act.buzzer.value()), (1, 1))
        self.command(0, 100)
        self.assertEqual((self.act.fan.value(), self.act.buzzer.value()), (0, 0))
        self.command(100, 0, True, True)
        self.act.shutdown()
        self.assertEqual((self.act.fan.value(), self.act.buzzer.value()), (0, 0))
        self.assertTrue(all(p.closed for p in self.act.servos))


if __name__ == '__main__':
    unittest.main()
