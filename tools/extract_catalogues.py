#!/usr/bin/env python3
"""Read the section tables out of the catalogues' text into a rows file for generate_profiles.py.

    pdftotext -layout Hot20Rolled20Cat_Edition9_2019.pdf hr.txt      # Liberty HRSSP 9th ed.
    pdftotext -layout atm_dct_sshs_aug13_.pdf dct.txt                 # ATM DCT hollow sections 2013
    python3 tools/extract_catalogues.py hr.txt dct.txt rows.json

Each row is {family, category, name, kind, dims, mass, area, source, ...}, every number as the
table prints it. The parsers are tied to those two editions' layouts: a new edition needs its
tables re-read (see docs/maintaining.md). The script prints "DIFFERS" where one section appears
in two tables with different figures, and a count per family: compare both with the tables.

Keep the catalogues out of this repository: download them, extract, and delete them."""
import json, re, sys

hr = open(sys.argv[1]).read().split("\n")
hs = open(sys.argv[2]).read().split("\n")
rows = []
num = r"(\d+(?:\.\d+)?)"

def block(lines, start_pat, n):
    """The lines of the table whose title matches, up to the next table's title."""
    i = next(k for k, l in enumerate(lines) if re.search(start_pat, l))
    out = [lines[i]]
    for l in lines[i + 1:i + n]:
        if re.search(r"\bTable \d+", l):
            break
        out.append(l)
    return out

# Universal beams and columns: "610 UB 125 611.6 229.0 19.6 11.9 14.0 572.4 48.1 5.54 16000 ...", continuation rows drop the series.
for fam, pat, cat in (("UB", r"Table 9 Universal Beams . Dimensions", "Universal Beam"), ("UC", r"Table 11 Universal Columns . Dimensions", "Universal Column")):
    series = None
    for l in block(hr, pat, 45):
        t = l.split()
        if len(t) >= 3 and t[1] == fam:
            series, t = t[0], t[2:]
        elif series is None or not t or not re.fullmatch(r"\d+(\.\d+)?", t[0]) or len(t) < 10:
            continue
        mass, d, bf, tf, tw, r1, d1, _, _, ag = t[:10]
        if "Table" in l:
            continue
        rows.append({"family": fam, "category": cat, "name": f"{series}{fam}{mass}", "kind": "i_beam",
                     "dims": {"height": d, "width": bf, "flange": tf, "web": tw, "root_radius": r1},
                     "mass": mass, "area": ag, "source": "liberty-hrssp-9"})

# Parallel flange channels: "380 PFC 55.2 380 100 17.5 10.0 14.0 345 34.5 5.14 7030"
for l in block(hr, r"Table 15 Parallel Flange Channels . Dimensions", 25):
    t = l.split()
    if len(t) >= 12 and t[1] == "PFC":
        _, _, mass, d, bf, tf, tw, r1, d1, _, _, ag = t[:12]
        rows.append({"family": "PFC", "category": "Parallel Flange Channel", "name": f"{t[0]}PFC", "kind": "channel",
                     "dims": {"height": d, "width": bf, "flange": tf, "web": tw, "root_radius": r1},
                     "mass": mass, "area": ag, "source": "liberty-hrssp-9"})

# Angles: "200 x 200 x 26 EA 76.8 26.0 18.0 5.0 6.69 9780", continuation "20 EA 60.1 20.0 18.0 5.0 9.00 7660".
for fam, pat, cat, ratios in (("EA", r"Table 19 Equal Angles . x-axis and y-axis . Dimensions", "Equal Angle", 1),
                              ("UA", r"Table 22 Unequal Angles . x-axis and y-axis . Dimensions", "Unequal Angle", 2)):
    legs = None
    for l in block(hr, pat, 70):
        if "Table 2" in l and fam not in ("EA",) and "Properties for Assessing" in l:
            break
        m = re.match(r"\s*(\d+) x (\d+) x (\d+) " + fam + r"\s+(.*)", l)
        c = re.match(r"\s*(\d+) " + fam + r"\s+(.*)", l)
        if m:
            legs = (m.group(1), m.group(2))
            nominal, rest = m.group(3), m.group(4)
        elif c and legs:
            nominal, rest = c.group(1), c.group(2)
        else:
            if "Properties for Assessing" in l:
                legs = None
            continue
        t = rest.split()
        mass, thick, r1, r2 = t[:4]
        ag = t[4 + ratios]
        rows.append({"family": fam, "category": cat, "name": f"{legs[0]}x{legs[1]}x{nominal}{fam}", "kind": "angle",
                     "dims": {"width": legs[0], "height": legs[1], "thickness": thick, "root_radius": r1, "toe_radius": r2},
                     "mass": mass, "area": ag, "source": "liberty-hrssp-9"})

# Merchant bar: rounds and squares (two side-by-side tables), flats (a grid by thickness).
i = next(k for k, l in enumerate(hr) if "Table 3 Rounds" in l)
for l in hr[i + 2:i + 40]:
    if "Standard Length" in l and "Table" not in l and not re.match(r"\s*\d", l):
        break
    m = re.match(r"\s*(\d+)\s+(\d*\.\d+)", l)
    if m:
        rows.append({"family": "RB", "category": "Round Bar", "name": f"{m.group(1)} RB", "kind": "round_bar",
                     "dims": {"diameter": m.group(1)}, "mass": m.group(2), "source": "liberty-hrssp-9"})
    s = re.search(r"\S\s{8,}(\d+)\*?\s+(\d*\.\d+)\s*$", l)
    if s:
        rows.append({"family": "SQ", "category": "Square Bar", "name": f"{s.group(1)} SQ", "kind": "bar",
                     "dims": {"width": s.group(1), "height": s.group(1)}, "mass": s.group(2), "source": "liberty-hrssp-9"})
i = next(k for k, l in enumerate(hr) if "Table 5 Flats" in l)
hdr = next(l for l in hr[i:i + 6] if "Width (mm)" in l)
cols = [(m.start() + len(m.group()), m.group()) for m in re.finditer(r"\d+", hdr)]
for l in hr[i + 3:i + 20]:
    m = re.match(r"\s*(\d+)\s", l)
    if not m or "Standard" in l:
        continue
    width = m.group(1)
    for v in re.finditer(r"\d*\.\d+", l):
        end = v.end()
        thick = min(cols, key=lambda c: abs(c[0] - end))[1]
        rows.append({"family": "FL", "category": "Flat Bar", "name": f"{width}x{thick} FL", "kind": "bar",
                     "dims": {"width": width, "height": thick}, "mass": v.group(), "source": "liberty-hrssp-9"})

# Hollow sections: every CHS, RHS and SHS table.
def corner(t):
    t = float(t)
    return (2.0 * t, 1.0 * t) if t <= 3.0 else (2.5 * t, 1.5 * t)

seen = {}
grade = None
# Only the section tables (3.1-x, "DIMENSIONS AND PROPERTIES"), not the member capacity tables after them.
first = next(k for k, l in enumerate(hs) if l.lstrip("\f").startswith("TABLE 3.1-1"))
last = next(k for k, l in enumerate(hs) if k > first and re.match(r"\f?(TABLE 3\.[2-9]|TABLE [4-9])", l))
for l in hs[first:last]:
    g = re.search(r"AS/NZS 1163 Grade (C\d+L0)", l)
    if g:
        grade = g.group(1)
    for fam, cat in (("CHS", "Circular Hollow Section"), ("RHS", "Rectangular Hollow Section"), ("SHS", "Square Hollow Section")):
        if fam == "CHS":
            m = re.match(r"\s*(\d+\.\d)\s+x\s+(\d+\.\d)\s+CHS\s+(\S+)\s+\S+\s+\S+\s+\S+\s+(\d+)\s", l)
            c = re.match(r"\s{8,}(\d+\.\d)\s+CHS\s+(\S+)\s+\S+\s+\S+\s+\S+\s+(\d+)\s", l)
            if m:
                last = m.group(1); key = (last, m.group(2)); mass, ag = m.group(3), m.group(4)
            elif c and seen.get("CHS_last"):
                last = seen["CHS_last"]; key = (last, c.group(1)); mass, ag = c.group(2), c.group(3)
            else:
                continue
            seen["CHS_last"] = last
            name = f"{key[0]}x{key[1]} CHS"
            dims = {"diameter": key[0], "wall": key[1]}
        else:
            m = re.match(r"\s*(\d+) x (\d+) x (\d+\.\d)\s+" + fam + r"\s+(\S+)\s+\S+\s+\S+\s+\S+\s+\S+\s+(\d+)\s", l)
            c = re.match(r"\s{4,}(\d+\.\d)\s+" + fam + r"\s+(\S+)\s+\S+\s+\S+\s+\S+\s+\S+\s+(\d+)\s", l)
            if fam == "SHS":
                m = re.match(r"\s*(\d+) x (\d+) x (\d+\.\d)\s+SHS\s+(\S+)\s+\S+\s+\S+\s+\S+\s+(\d+)\s", l)
                c = re.match(r"\s{4,}(\d+\.\d)\s+SHS\s+(\S+)\s+\S+\s+\S+\s+\S+\s+(\d+)\s", l)
            bare = re.match(r"\s*(\d+) x (\d+) x (\d+\.\d)\s+" + fam + r"(?!\s+\d)", l)
            if bare:
                # A size whose numbers slipped onto another line: it still starts a new size.
                seen[fam] = (bare.group(1), bare.group(2))
                continue
            if m:
                seen[fam] = (m.group(1), m.group(2)); wall, mass, ag = m.group(3), m.group(4), m.group(5)
            elif c and seen.get(fam):
                wall, mass, ag = c.group(1), c.group(2), c.group(3)
            else:
                continue
            d, b = seen[fam]
            name = f"{d}x{b}x{wall} {fam}"
            ro, ri = corner(wall)
            dims = {"width": b, "height": d, "wall": wall, "outer_radius": f"{ro:g}", "inner_radius": f"{ri:g}"}
        row = {"family": fam, "category": cat, "name": name.replace(" ", ""), "kind": {"CHS": "round_tube"}.get(fam, "rect_tube"),
               "dims": dims, "mass": mass, "area": ag, "source": "atm-dcths-2013", "grade": grade}
        old = next((r for r in rows if r["name"] == row["name"]), None)
        if old:
            if (old["mass"], old.get("area")) != (row["mass"], row["area"]):
                print("DIFFERS", old["name"], old["grade"], old["mass"], old["area"], "vs", grade, row["mass"], row["area"])
            old.setdefault("grades", [old["grade"]]).append(grade)
        else:
            rows.append(row)

json.dump(rows, open(sys.argv[3], "w"), indent=1)
from collections import Counter
print(Counter(r["family"] for r in rows))
