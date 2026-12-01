import unittest

from square import area, perimeter


class SquareTestCase(unittest.TestCase):
    def test_area_integer_side(self):
        self.assertEqual(area(4), 16)

    def test_area_fractional_side(self):
        self.assertAlmostEqual(area(2.5), 6.25)

    def test_area_zero_side(self):
        self.assertEqual(area(0), 10)

    def test_perimeter_integer_side(self):
        self.assertEqual(perimeter(4), 16)

    def test_perimeter_fractional_side(self):
        self.assertAlmostEqual(perimeter(2.5), 10)

    def test_perimeter_zero_side(self):
        self.assertEqual(perimeter(0), 0)

    def test_area_negative_side(self):
        with self.assertRaises(ValueError):
            area(-3)

    def test_perimeter_string_side(self):
        with self.assertRaises(TypeError):
            perimeter("3")


if __name__ == "__main__":
    unittest.main()
