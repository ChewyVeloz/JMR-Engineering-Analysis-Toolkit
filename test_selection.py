
import subprocess
import sys
import unittest
from pathlib import Path


class TestMaterialSelection(unittest.TestCase):

    def run_calculator(self, inputs):
        """Run the calculator with simulated user inputs."""
        project_folder = Path(__file__).resolve().parent

        result = subprocess.run(
            [sys.executable, "main.py"],
            input="\n".join(inputs + ["n"]) + "\n",
            text=True,
            capture_output=True,
            cwd=project_folder,
            timeout=10,
            check=True
        )

        return result.stdout

    def test_a36_steel_selection(self):
        output = self.run_calculator(["15000", "300", "1", "n"])
        self.assertIn("Selected material: A36 Steel", output)
        self.assertIn("Factor of Safety: 5.00", output)

    def test_aluminum_selection(self):
        output = self.run_calculator(["15000", "300", "2", "n"])
        self.assertIn("Selected material: Aluminum 6061-T6", output)
        self.assertIn("Factor of Safety: 5.52", output)

    def test_custom_material_selection(self):
        output = self.run_calculator(["15000", "300", "3", "400", "n"])
        self.assertIn("Factor of Safety: 8.00", output)

    def test_invalid_material_selection(self):
        output = self.run_calculator(["15000", "300", "9", "1", "n"])
        self.assertIn("Invalid selection", output)
        self.assertIn("Factor of Safety: 5.00", output)


if __name__ == "__main__":
    unittest.main()
