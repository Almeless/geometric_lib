import unittest

from rectangle import area, perimeter


class RectangleTestCase(unittest.TestCase):
    def test_area_integer_sides(self):
        self.assertEqual(area(3, 4), 12)

    def test_area_equal_sides(self):
        self.assertEqual(area(10, 10), 100)

    def test_area_fractional_sides(self):
        self.assertAlmostEqual(area(1.5, 4), 6)

    def test_area_zero_side(self):
        self.assertEqual(area(10, 0), 0)

    def test_perimeter_integer_sides(self):
        self.assertEqual(perimeter(3, 4), 14)

    def test_perimeter_fractional_sides(self):
        self.assertAlmostEqual(perimeter(1.5, 2.5), 8)

    def test_area_negative_side(self):
        with self.assertRaises(ValueError):
            area(-3, 4)

    def test_perimeter_string_sides(self):
        with self.assertRaises(TypeError):
            perimeter("3", "4")


if __name__ == "__main__":
    unittest.main()
