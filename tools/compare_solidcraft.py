#!/usr/bin/env python3
"""Compare what SolidCraft made of every profile with the checker's own figures.

    python3 tools/compare_solidcraft.py solidcraft-report.csv

The report comes from tools/solidcraft/confirm_library.rs run inside SolidCraft (docs/checking.md):
for each profile SolidCraft read from the profiles folder, the area, mass per metre and second
moments SolidCraft computes (frame.profile.properties) and the volume of a 1 m Frame Member it
built from it. This script checks that SolidCraft read every profile, built every one as one solid,
and agrees with check/check_profiles.py, an independent computation from the same dimensions, to a
relative 1e-6 (in practice they agree to rounding, about 1e-14), and that each member's volume is its
area times its 1000 mm length.
"""

import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "check"))
import check_profiles as c  # noqa: E402


def rel(a: float, b: float) -> float:
    return abs(a - b) / max(abs(b), 1e-9)


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print(__doc__)
        return 2
    ours = {}
    for path in sorted(c.PROFILES.rglob("*.json")):
        for p in json.loads(path.read_text(encoding="utf-8"))["profiles"]:
            ours[p["name"]] = c.properties(c.section(p["section"]["profile"]))
    rows = list(csv.DictReader(open(argv[0], newline="")))
    problems, worst = [], dict.fromkeys(("area", "mass", "ixx", "iyy", "member"), 0.0)
    for r in rows:
        n = r["name"]
        if r["error"] or not r["area_mm2"]:
            problems.append(f"{n}: SolidCraft: {r['error'] or 'no properties'}")
            continue
        o = ours.get(n)
        if o is None:
            problems.append(f"{n}: SolidCraft read it but the library has no such profile")
            continue
        a, m, ix, iy, v = (float(r[k]) for k in ("area_mm2", "mass_kg_m", "ixx_mm4", "iyy_mm4", "member_volume_mm3"))
        pairs = {"area": (a, o.area), "mass": (m, o.mass), "ixx": (ix, o.ix), "iyy": (iy, o.iy), "member": (v / 1000.0, a)}
        for k, (got, want) in pairs.items():
            d = rel(got, want)
            worst[k] = max(worst[k], d)
            if d > 1e-6:
                problems.append(f"{n}: {k} SolidCraft {got:.6g}, checker {want:.6g} ({d:.1e})")
    missing = sorted(set(ours) - {r["name"] for r in rows})
    for n in missing:
        problems.append(f"{n}: in the library but SolidCraft didn't read it")
    print(f"SolidCraft read {len(rows)} of the library's {len(ours)} profiles")
    print("largest relative difference, SolidCraft against the checker: " + ", ".join(f"{k} {v:.1e}" for k, v in worst.items()))
    for p in problems:
        print(f"problem: {p}")
    print(f"{len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
