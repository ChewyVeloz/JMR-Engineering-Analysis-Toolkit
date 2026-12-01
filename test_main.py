
import unittest
from main import calculate_stress, calculate_factor_of_safety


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



class TestFactorOfSafety(unittest.TestCase):

    def test_factor_of_safety(self):
        result = calculate_factor_of_safety(50, 250)
        self.assertAlmostEqual(result, 5.0)

    def test_compressive_factor_of_safety(self):
        result = calculate_factor_of_safety(-50, 250)
        self.assertAlmostEqual(result, 5.0)

    def test_zero_stress(self):
        with self.assertRaises(ValueError):
            calculate_factor_of_safety(0, 250)

    def test_zero_yield_strength(self):
        with self.assertRaises(ValueError):
            calculate_factor_of_safety(50, 0)

    def test_negative_yield_strength(self):
        with self.assertRaises(ValueError):
            calculate_factor_of_safety(50, -250)


if __name__ == "__main__":
    unittest.main()