from decimal import Decimal
from unittest import TestCase

from pathlib import Path
from runpy import run_path

hebe = run_path(str(Path(__file__).resolve().parents[2] / 'research-data' / 'hebe.py'))
REDSHIFT = hebe['REDSHIFT']
observed_microns = hebe['observed_microns']


class HebeCheck(TestCase):
    def test_angstrom_to_micron_at_zero_redshift(self):
        self.assertEqual(observed_microns(10000, Decimal("0")), Decimal("1"))

    def test_line_predictions(self):
        # Approximate labels independently read from NASA's NIRSpec spectrum.
        self.assertAlmostEqual(observed_microns(1640, REDSHIFT), Decimal("1.90"), places=2)
        self.assertAlmostEqual(observed_microns(4342, REDSHIFT), Decimal("5.03"), places=2)
