#!/usr/bin/env python3
"""Tests of the checker's maths against closed forms. Run: python3 check/test_check_profiles.py"""

import math
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_profiles as c  # noqa: E402


def props(profile):
    return c.properties(c.section(profile))


class ClosedForms(unittest.TestCase):
    def close(self, got, want, rel=1e-12):
        self.assertLessEqual(abs(got - want), rel * max(abs(want), 1.0), f"{got} vs {want}")

    def test_a_flat_bar_is_bh_and_bh3_over_12(self):
        p = props({"kind": "bar", "width": "50 mm", "height": "10 mm"})
        self.close(p.area, 500.0)
        self.close(p.ix, 50 * 10**3 / 12)
        self.close(p.iy, 10 * 50**3 / 12)
        self.close(p.zx, 50 * 10**2 / 6)

    def test_a_round_bar_is_pi_d4_over_64(self):
        p = props({"kind": "round_bar", "diameter": "20 mm"})
        self.close(p.area, math.pi * 100, 1e-13)
        self.close(p.ix, math.pi * 20**4 / 64, 1e-13)

    def test_a_tube_is_the_difference_of_two_circles(self):
        p = props({"kind": "round_tube", "diameter": "60.3 mm", "wall": "3.6 mm"})
        D, d = 60.3, 60.3 - 7.2
        self.close(p.area, math.pi * (D * D - d * d) / 4, 1e-13)
        self.close(p.ix, math.pi * (D**4 - d**4) / 64, 1e-13)
        self.close(p.mass, math.pi * (D * D - d * d) / 4 * 7.85e-3, 1e-13)

    def test_rounded_corners_take_away_4_minus_pi_r2(self):
        p = props({"kind": "bar", "width": "40 mm", "height": "30 mm", "corner_radius": "5 mm"})
        self.close(p.area, 40 * 30 - (4 - math.pi) * 25, 1e-13)

    def test_an_angles_root_fillet_adds_r2_times_1_minus_pi_over_4(self):
        # 100 x 100 x 10 angle, root radius 8, no toe radius: two legs, less their overlap, plus the fillet.
        p = props({"kind": "angle", "width": "100 mm", "height": "100 mm", "thickness": "10 mm", "root_radius": "8 mm", "toe_radius": "0.000001 mm"})
        want = 100 * 10 * 2 - 10 * 10 + 64 * (1 - math.pi / 4)
        self.close(p.area, want, 1e-9)
        # Symmetric about its 45° line: the centroid is on it.
        self.close(p.cx, p.cy, 1e-12)

    def test_a_channel_without_radii_is_three_rectangles(self):
        p = props({"kind": "channel", "height": "100 mm", "width": "50 mm", "web": "5 mm", "flange": "8 mm", "root_radius": "0.000001 mm"})
        self.close(p.area, 2 * 50 * 8 + (100 - 16) * 5, 1e-9)
        ix = 50 * 100**3 / 12 - (50 - 5) * (100 - 16) ** 3 / 12
        self.close(p.ix, ix, 1e-9)

    def test_bad_profiles_are_refused(self):
        for bad in (
            {"kind": "channel", "height": "100 mm", "width": "50 mm", "web": "5 mm"},
            {"kind": "channel", "height": "100 mm", "width": "50 mm", "web": "5 mm", "flange": "8 mm", "colour": "red"},
            {"kind": "round_tube", "diameter": "20 mm", "wall": "10 mm"},
            {"kind": "bar", "width": "-5 mm", "height": "5 mm"},
            {"kind": "bar", "width": "5 in", "height": "5 mm"},
            {"kind": "wing", "width": "5 mm"},
        ):
            with self.assertRaises(c.BadProfile, msg=str(bad)):
                c.section(bad)


if __name__ == "__main__":
    unittest.main()
