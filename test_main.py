
import unittest
from main import calculate_stress


class TestAxialStress(unittest.TestCase):

    def test_tensile_stress(self):
        result = calculate_stress(15000, 300)
        self.assertAlmostEqual(result, 50.0)

    def test_compressive_stress(self):
        result = calculate_stress(-1200, 100)
        self.assertAlmostEqual(result, -12.0)

    def test_zero_area(self):
        with self.assertRaises(ValueError):
            calculate_stress(10000, 0)

    def test_negative_area(self):
        with self.assertRaises(ValueError):
            calculate_stress(10000, -200)


if __name__ == "__main__":
    unittest.main()
