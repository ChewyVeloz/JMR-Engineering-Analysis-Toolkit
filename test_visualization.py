
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import matplotlib
matplotlib.use("Agg")

from visualization import plot_stress_vs_force


class TestVisualization(unittest.TestCase):

    def test_invalid_area(self):
        with self.assertRaises(ValueError):
            plot_stress_vs_force(area_mm2=0)

    def test_unknown_material(self):
        with self.assertRaises(ValueError):
            plot_stress_vs_force(material_name="Unknown Material")

   
    def test_graph_saved(self):
        with TemporaryDirectory() as folder:
            output_file = (
                Path(folder)
                / "Documents"
                / "JMR Engineering Analysis Toolkit"
                / "plots"
                / "stress_vs_force.png"
            )

            with patch("visualization.Path.home", return_value=Path(folder)):
                with patch("visualization.plt.show"):
                    plot_stress_vs_force()

            self.assertTrue(output_file.exists())


if __name__ == "__main__":
    unittest.main()
