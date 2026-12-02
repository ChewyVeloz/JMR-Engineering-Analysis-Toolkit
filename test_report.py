
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from report import generate_report


class TestPDFReport(unittest.TestCase):


    def test_report_created(self):
        with TemporaryDirectory() as folder:
            with patch("report.Path.home", return_value=Path(folder)):
                report_path = generate_report(
                    material_name="A36 Steel",
                    force_n=15000,
                    area_mm2=300,
                    yield_strength_mpa=250
                )

            self.assertTrue(Path(report_path).is_file())
            self.assertEqual(
                Path(report_path).parent,
                Path(folder)
                / "Documents"
                / "JMR Engineering Analysis Toolkit"
                / "reports"
            )

            self.assertTrue(Path(report_path).exists())
            self.assertEqual(Path(report_path).suffix.lower(), ".pdf")
            self.assertGreater(Path(report_path).stat().st_size, 0)


if __name__ == "__main__":
    unittest.main()
