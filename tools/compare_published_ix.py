#!/usr/bin/env python3
"""Compare each section's second moment of area with the one its catalogue publishes.

    pdftotext -layout Hot20Rolled20Cat_Edition9_2019.pdf hr.txt
    pdftotext -layout atm_dct_sshs_aug13_.pdf dct.txt
    python3 tools/compare_published_ix.py hr.txt dct.txt

A third, independent check (the mills' own calculations, which this repository doesn't keep):
mass and area can trade one dimension off against another, Ix much less so. It reads Ix (10^6 mm^4,
three significant figures) from Liberty's Tables 9, 11, 15, 19 and 22 and ATM's Tables 3.1-1 to
3.1-6, computes each section's Ix from its profile with check/check_profiles.py, and reports those
outside the published rounding. For angles the tables' x and y are the principal axes (n and p are
the rectangular ones), so an angle's published Ix is compared with its major principal moment.
"""

import json
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "check"))
import check_profiles as c  # noqa: E402


def table(lines, pat, n=70):
    i = next(k for k, l in enumerate(lines) if re.search(pat, l))
    out = []
    for l in lines[i + 1:i + n]:
        if re.search(r"\bTable \d+", l):
            break
        out.append(l)
    return out


def published(hr, hs):
    pub = {}
    for fam, pat in (("UB", r"Table 9 Universal Beams . Dimensions"), ("UC", r"Table 11 Universal Columns . Dimensions")):
        series = None
        for l in table(hr, pat):
            t = l.split()
            if len(t) >= 3 and t[1] == fam:
                series, t = t[0], t[2:]
            elif series is None or len(t) < 11 or not re.fullmatch(r"\d+(\.\d+)?", t[0]):
                continue
            pub[f"{series}{fam}{t[0]}"] = float(t[10])
    for l in table(hr, r"Table 15 Parallel Flange Channels . Dimensions"):
        t = l.split()
        if len(t) >= 15 and t[1] == "PFC":  # ... Ag, XL, XO, Ix
            pub[f"{t[0]}PFC"] = float(t[14])
    for fam, pat, at in (("EA", r"Table 19 Equal Angles . x-axis and y-axis . Dimensions", 8),
                         ("UA", r"Table 22 Unequal Angles . x-axis and y-axis . Dimensions", 9)):
        legs = None
        for l in table(hr, pat):
            m = re.match(r"\s*(\d+) x (\d+) x (\d+) " + fam + r"\s+(.*)", l)
            cc = re.match(r"\s*(\d+) " + fam + r"\s+(.*)", l)
            if m:
                legs = (m.group(1), m.group(2))
                nom, rest = m.group(3), m.group(4)
            elif cc and legs:
                nom, rest = cc.group(1), cc.group(2)
            else:
                continue
            pub[f"{legs[0]}x{legs[1]}x{nom}{fam}"] = float(rest.split()[at])
    first = next(k for k, l in enumerate(hs) if l.lstrip("\f").startswith("TABLE 3.1-1"))
    last = next(k for k, l in enumerate(hs) if k > first and re.match(r"\f?TABLE 3\.[2-9]", l))
    cur = {}
    for l in hs[first:last]:
        for fam, ratios in (("RHS", 2), ("SHS", 1), ("CHS", 1)):
            if fam == "CHS":
                m = re.match(r"\s*(\d+\.\d)\s+x\s+(\d+\.\d)\s+CHS\s+(.*)", l)
                cc = re.match(r"\s{8,}(\d+\.\d)\s+CHS\s+(.*)", l)
                if m:
                    cur[fam] = m.group(1)
                    wall, rest = m.group(2), m.group(3)
                elif cc and fam in cur:
                    wall, rest = cc.group(1), cc.group(2)
                else:
                    continue
                name = f"{cur[fam]}x{wall}CHS"
            else:
                m = re.match(r"\s*(\d+) x (\d+) x (\d+\.\d)\s+" + fam + r"\s+(.*)", l)
                cc = re.match(r"\s{4,}(\d+\.\d)\s+" + fam + r"\s+(.*)", l)
                bare = re.match(r"\s*(\d+) x (\d+) x (\d+\.\d)\s+" + fam + r"(?!\s+\d)", l)
                if bare and not m:
                    cur[fam] = (bare.group(1), bare.group(2))
                    continue
                if m:
                    cur[fam] = (m.group(1), m.group(2))
                    wall, rest = m.group(3), m.group(4)
                elif cc and fam in cur:
                    wall, rest = cc.group(1), cc.group(2)
                else:
                    continue
                name = f"{cur[fam][0]}x{cur[fam][1]}x{wall}{fam}"
            t = rest.split()  # mass, surface per m, per t, ratios..., Ag, Ix
            try:
                pub.setdefault(name, float(t[3 + ratios + 1]))
            except (IndexError, ValueError):
                pass
    return pub


def computed():
    out = {}
    for path in sorted(c.PROFILES.rglob("*.json")):
        for p in json.loads(path.read_text(encoding="utf-8"))["profiles"]:
            sec = c.section(p["section"]["profile"])
            a, sx, sy, xx, yy, xy = c.moments(sec.loops)
            cx, cy = sx / a, sy / a
            ixx, iyy, ixy = yy - a * cy * cy, xx - a * cx * cx, xy - a * cx * cy
            if sec.kind == "angle":
                ixx = (ixx + iyy) / 2 + math.hypot((ixx - iyy) / 2, ixy)
            out[p["name"]] = ixx / 1e6
    return out


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    pub = published(Path(argv[0]).read_text().split("\n"), Path(argv[1]).read_text().split("\n"))
    ours = computed()
    off = []
    compared = 0
    for name, ix in sorted(pub.items()):
        if name not in ours:
            continue
        compared += 1
        allow = 0.5 * 10 ** (math.floor(math.log10(ix)) - 2) * 1.01
        if abs(ours[name] - ix) > allow:
            off.append(f"{name}: Ix {ours[name]:.4g} from its profile, published {ix:g} ({100 * (ours[name] - ix) / ix:+.2f} %)")
    print(f"{compared} sections compared with their published Ix; {len(off)} outside the published rounding")
    for o in off:
        print(f"  {o}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
