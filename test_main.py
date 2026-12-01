
import unittest
from unittest.mock import patch
from main import calculate_stress, calculate_factor_of_safety, read_number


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


class TestInputValidation(unittest.TestCase):

    def test_invalid_text(self):
        with patch("builtins.input", side_effect=["abc", "15000"]):
            result = read_number("Force: ")
        self.assertEqual(result, 15000.0)

    def test_zero_area(self):
        with patch("builtins.input", side_effect=["0", "300"]):
            result = read_number("Area: ", positive=True)
        self.assertEqual(result, 300.0)

    def test_zero_force(self):
        with patch("builtins.input", side_effect=["0", "-1200"]):
            result = read_number("Force: ", nonzero=True)
        self.assertEqual(result, -1200.0)

    def test_infinite_value(self):
        with patch("builtins.input", side_effect=["inf", "250"]):
            result = read_number("Yield strength: ", positive=True)
        self.assertEqual(result, 250.0)

if __name__ == "__main__":
    unittest.main()