
import unittest
from materials import get_material


class TestMaterialsLibrary(unittest.TestCase):

    def test_a36_steel(self):
        material = get_material("A36 Steel")
        self.assertEqual(material["yield_strength_mpa"], 250)

    def test_aluminum_6061(self):
        material = get_material("Aluminum 6061-T6")
        self.assertEqual(material["yield_strength_mpa"], 276)

    def test_unknown_material(self):
        with self.assertRaises(ValueError):
            get_material("Unknown Material")

    def test_material_copy(self):
        material = get_material("A36 Steel")
        material["yield_strength_mpa"] = 100

        original = get_material("A36 Steel")
        self.assertEqual(original["yield_strength_mpa"], 250)


if __name__ == "__main__":
    unittest.main()
