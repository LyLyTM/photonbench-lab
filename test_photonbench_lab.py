import unittest
from fractions import Fraction

import photonbench_lab as p


class Grid46(unittest.TestCase):
    def test_anon_agents_on_grid(self):
        self.assertEqual(p.grid_hits(696, 46), [32])
        self.assertEqual(p.grid_hits(739, 46), [34])

    def test_optimizer_off_grid(self):
        self.assertEqual(p.grid_hits(511, 46), [])
        self.assertEqual(p.grid_hits(558, 46), [])

    def test_full_statement_mixed(self):
        # 94,6 không nằm trên lưới k/46; 97,8 thì có: 45/46
        self.assertEqual(p.grid_hits(946, 46), [])
        self.assertEqual(p.grid_hits(978, 46), [45])

    def test_nearest_grid_values(self):
        near = dict(p.nearest_grid(511, 46))
        self.assertEqual(near[23], Fraction(50))
        self.assertEqual(near[24], Fraction(2400, 46))


class Grid32And12(unittest.TestCase):
    def test_heldout(self):
        self.assertEqual(p.grid_hits(625, 32), [20])
        self.assertEqual(p.grid_hits(854, 32), [])

    def test_devices_off_grid(self):
        for printed in (320, 740, 610):
            self.assertEqual(p.grid_hits(printed, 12), [])


class SmallestDenominator(unittest.TestCase):
    def test_off_grid_rates(self):
        self.assertEqual(p.smallest_denominator(511), (23, 45))
        self.assertEqual(p.smallest_denominator(558), (24, 43))
        self.assertEqual(p.smallest_denominator(946), (35, 37))
        self.assertEqual(p.smallest_denominator(854), (35, 41))


class Gains(unittest.TestCase):
    def test_info_gain(self):
        g = p.info_gain()
        self.assertEqual(g["sol"]["gain_points"], Fraction(25))
        self.assertEqual(g["astra"]["gain_points"], Fraction(239, 10))
        self.assertAlmostEqual(float(g["sol"]["fail_cut_pct"]), 82.24, places=2)
        self.assertAlmostEqual(float(g["astra"]["fail_cut_pct"]), 91.57, places=2)

    def test_most_of_gain_bounds(self):
        b = p.most_of_gain_bounds("sol")
        self.assertAlmostEqual(float(b["unsimulatable_share_pct"]), 41.30, places=2)
        self.assertAlmostEqual(float(b["avg_gain_19_above"]), 30.26, places=2)
        self.assertAlmostEqual(float(b["avg_gain_27_below"]), 21.30, places=2)

    def test_heldout_frames(self):
        f = p.heldout_frames()
        self.assertEqual(f["gap_points"], Fraction(229, 10))
        self.assertEqual(f["budget_ratio"], Fraction(10))
        self.assertAlmostEqual(float(f["fail_cut_pct"]), 61.07, places=2)
        self.assertAlmostEqual(float(f["program_share_of_gap_pct"]), 12.66, places=2)

    def test_device_frames(self):
        d = p.device_frames()
        self.assertEqual(d["astra"]["gain_points"], Fraction(42))
        self.assertEqual(d["sol"]["gain_points"], Fraction(29))


class ProgramAndWilson(unittest.TestCase):
    def test_program_interval_contains_zero(self):
        iv = p.program_interval()
        self.assertTrue(iv["contains_zero"])
        self.assertEqual(iv["width_points"], Fraction(77, 10))
        self.assertAlmostEqual(iv["implied_z"], 1.48, places=2)

    def test_wilson_all_46(self):
        lo, hi = p.wilson(46, 46)
        self.assertAlmostEqual(lo, 92.29, places=2)
        self.assertAlmostEqual(hi, 100.0, places=6)

    def test_wilson_anon(self):
        lo, hi = p.wilson(32, 46)
        self.assertAlmostEqual(lo, 55.19, places=2)
        self.assertAlmostEqual(hi, 80.92, places=2)


if __name__ == "__main__":
    unittest.main()
