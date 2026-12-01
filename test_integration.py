
import runpy
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch


class TestGraphIntegration(unittest.TestCase):

    def test_custom_material_graph(self):
        output = StringIO()

        with patch(
            "builtins.input",
            side_effect=["15000", "300", "3", "400", "y", "n"]
        ), patch(
            "visualization.plot_stress_vs_force"
        ) as mock_graph, redirect_stdout(output):

            runpy.run_module("main", run_name="__main__")

        mock_graph.assert_called_once()

        arguments = mock_graph.call_args.kwargs
        self.assertEqual(arguments["area_mm2"], 300.0)
        self.assertEqual(arguments["yield_strength_mpa"], 400.0)

        self.assertIn("Factor of Safety: 8.00", output.getvalue())

    def test_skip_graph(self):
        output = StringIO()

        with patch(
            "builtins.input",
            side_effect=["15000", "300", "1", "n", "n"]
        ), patch(
            "visualization.plot_stress_vs_force"
        ) as mock_graph, redirect_stdout(output):

            runpy.run_module("main", run_name="__main__")

        mock_graph.assert_not_called()
        self.assertIn("Graph generation skipped.", output.getvalue())


if __name__ == "__main__":
    unittest.main()
