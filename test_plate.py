import unittest
from plate import estimate


class PlateTests(unittest.TestCase):
    def test_one_cubic_metre(self):
        self.assertEqual(estimate(1000, 1000, 1000), (7850, 0))

    def test_fractional_thickness_and_price(self):
        mass, cost = estimate(1000, 1000, 2.5, 2, 1.5)
        self.assertAlmostEqual(mass, 39.25)
        self.assertAlmostEqual(cost, 58.875)

    def test_invalid_dimensions(self):
        for value in (0, -1, float("nan"), float("inf")):
            with self.subTest(value=value), self.assertRaises(ValueError):
                estimate(100, value, 2)

    def test_invalid_count(self):
        for value in (0, -1, 1.5, True):
            with self.subTest(value=value), self.assertRaises(ValueError):
                estimate(100, 100, 2, value)

    def test_invalid_price(self):
        for value in (-1, float("inf"), float("nan")):
            with self.subTest(value=value), self.assertRaises(ValueError):
                estimate(100, 100, 2, price_per_kg=value)
