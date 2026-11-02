import math
import unittest

from circle import area, perimeter


class CircleTestCase(unittest.TestCase):
    def test_area_unit_radius(self):
        self.assertAlmostEqual(area(1), math.pi)

    def test_area_integer_radius(self):
        self.assertAlmostEqual(area(3), 9 * math.pi)

    def test_area_fractional_radius(self):
        self.assertAlmostEqual(area(0.5), 0.25 * math.pi)

    def test_area_zero_radius(self):
        self.assertEqual(area(0), 0)

    def test_perimeter_unit_radius(self):
        self.assertAlmostEqual(perimeter(1), 2 * math.pi)

    def test_perimeter_integer_radius(self):
        self.assertAlmostEqual(perimeter(5), 10 * math.pi)

    def test_perimeter_zero_radius(self):
        self.assertEqual(perimeter(0), 0)

    def test_area_negative_radius(self):
        with self.assertRaises(ValueError):
            area(-2)

    def test_area_string_radius(self):
        with self.assertRaises(TypeError):
            area("2")


if __name__ == "__main__":
    unittest.main()
