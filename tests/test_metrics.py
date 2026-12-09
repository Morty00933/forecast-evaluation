import unittest
from datetime import date

import numpy as np

from forecast_evaluation import breakdown, compare, evaluate, grid


class Evaluation(unittest.TestCase):
    def test_grid(self):
        d = date(2020, 12, 28)
        rows = [("x", d, 10)]
        p = grid(["x", "y"], d, rows)
        s = evaluate(np.full_like(p, 10), p)
        self.assertEqual(s["rows"], 104)
        self.assertAlmostEqual(s["coverage"], 1 / 104)
        self.assertAlmostEqual(s["fa"], 1 / 104)
        self.assertFalse(s["passed"])
        for bad in (rows * 2, [("x", d, -1)], [("y", d, float("inf"))], [("z", d, 3)]):
            with self.assertRaises(ValueError):
                grid(["x", "y"], d, bad)
        with self.assertRaises(ValueError):
            evaluate(p, p)

    def test_zero(self):
        s = evaluate([[0, 0]], [[1, 3]])
        for k in ("wape", "bias", "fa"):
            self.assertIsNone(s[k])
        self.assertEqual((s["excess"], s["mae"], s["passed"]), (4, 2, False))

    def test_no_cancellation(self):
        s = evaluate([[10], [10]], [[12], [8]])
        self.assertEqual((s["fa"], s["bias"], s["passed"]), (0.8, 0, False))
        self.assertFalse(evaluate([[100]], [[106]])["passed"])
        self.assertTrue(evaluate([[100]], [[105]])["passed"])

    def test_blocks(self):
        x = np.ones((2, 52))
        self.assertEqual(len(breakdown(x, x)), 4)
        ci = compare(x, x, x * 0.5)
        self.assertEqual(ci, {"delta": 0.5, "low": 0.5, "high": 0.5, "valid": 2000})
