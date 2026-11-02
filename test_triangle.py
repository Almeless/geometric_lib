import unittest

from triangle import area, perimeter


class TriangleTestCase(unittest.TestCase):
    def test_area_integer_values(self):
        self.assertEqual(area(4, 3), 6)

    def test_area_fractional_result(self):
        self.assertAlmostEqual(area(5, 3), 7.5)

    def test_area_zero_height(self):
        self.assertEqual(area(4, 0), 0)

    def test_perimeter_integer_sides(self):
        self.assertEqual(perimeter(3, 4, 5), 12)

    def test_perimeter_equilateral(self):
        self.assertEqual(perimeter(2, 2, 2), 6)

    def test_perimeter_fractional_sides(self):
        self.assertAlmostEqual(perimeter(1.5, 2.5, 3), 7)

    def test_area_negative_base(self):
        with self.assertRaises(ValueError):
            area(-4, 3)

    def test_perimeter_impossible_triangle(self):
        with self.assertRaises(ValueError):
            perimeter(1, 2, 10)


if __name__ == "__main__":
    unittest.main()
