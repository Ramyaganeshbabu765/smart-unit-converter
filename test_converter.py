
import unittest
from converter import (
    convert_length,
    convert_weight,
    convert_temperature
)


class TestLength(unittest.TestCase):

    def test_km_to_m(self):
        self.assertEqual(convert_length(5, "km", "m"), 5000)

    def test_m_to_cm(self):
        self.assertEqual(convert_length(1, "m", "cm"), 100)


class TestWeight(unittest.TestCase):

    def test_kg_to_g(self):
        self.assertEqual(convert_weight(2, "kg", "g"), 2000)


class TestTemperature(unittest.TestCase):

    def test_celsius_to_fahrenheit(self):
        self.assertEqual(convert_temperature(100, "C", "F"), 212)

    def test_celsius_to_kelvin(self):
        self.assertEqual(convert_temperature(0, "C", "K"), 273.15)


if __name__ == "__main__":
    unittest.main()
