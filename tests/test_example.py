"""Numerical checks for Technical Analysis."""

import runpy
import unittest
from decimal import Decimal as D
from pathlib import Path

EXAMPLE = runpy.run_path(
    str(Path(__file__).resolve().parents[1] / "scripts/example.py")
)


class ExampleTest(unittest.TestCase):
    def test_breakout(self):
        breakout = EXAMPLE["breakout"]
        args = ([98, 100, 99], D("100.30"), 20, D("100.40"), D("100.70"), 10)
        self.assertEqual(breakout(*args), (D("100.20"), True, D("0.0989")))
        self.assertFalse(breakout([100], D("100.20"), 20, 101, 102, 10)[1])
