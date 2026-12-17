#!/usr/bin/env python3
"""Write profile files and their published figures from extracted or transcribed rows.

    python3 tools/generate_profiles.py rows.json                    # rows from extract_catalogues.py
    python3 tools/generate_profiles.py --pipe tools/transcribed/infrabuild-pipe-charts-2022.csv \
        --pipe tools/transcribed/atlas-pipe-dimensions-2012.csv
    python3 tools/generate_profiles.py rows.json --only "Equal Angle" --prune

It writes one file per section in ``profiles/<category>/<name>.json`` and updates that section's
row in ``check/published.csv``, leaving every other file and row as it is. ``--only`` limits it to
some categories; ``--prune`` also deletes files (and published rows) in the categories it wrote
that the rows no longer list. Review the diff and run ``check/check_profiles.py`` afterwards.

The reading rules (docs/maintaining.md, SOURCES.md) are applied here, so a regenerated file is the
same as a reviewed one:
- a UB's or UC's kg/m is a nominal designation, so its published mass is left empty (its gross area
  is checked instead);
- an angle whose toe radius is larger than its thickness gets a toe radius equal to the thickness
  (the most SolidCraft takes) and its area check is dropped, with a line printed for SOURCES.md;
- a published figure listed in ``SKIP_MASS`` is left empty, with its reason printed;
- the stock length is the standard length from the hot rolled catalogue's Table 2 where one is
  standard; for a hollow section, the shortest length Austube's Product Availability Guide packs it
  in (tools/transcribed/austube-pag-2014.csv); else none;
- a hot rolled section or merchant bar is grade 300 (300PLUS, the catalogue's standard grade);
- each profile names its grade as its SolidCraft ``material`` (schedule pipe names none), and its
  file carries that material with steel's density, 7.85 g/cm3, for a design that hasn't got it;
- a CHS the guide lists as pipe takes its nominal size and AS 1074 wall class as its name
  (``25NB-MED-PIPE``), its OD x t staying in the description.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROFILES = ROOT / "profiles"
PUBLISHED = ROOT / "check" / "published.csv"
HEADER = ["name", "source", "mass_kg_m", "area_mm2"]

PAG = ROOT / "tools" / "transcribed" / "austube-pag-2014.csv"

# AS 1074 wall classes as the guide abbreviates them: the name's word and the description's.
PIPE_CLASS = {"XL": ("XLT", "Extra Light"), "L": ("LT", "Light"), "M": ("MED", "Medium"), "H": ("HVY", "Heavy"), "XH": ("XHVY", "Extra Heavy")}

# The grade every hot rolled section and merchant bar is made in (HRSSP 9th ed., Grade Availability, Table 6).
HOT_ROLLED = "AS/NZS 3679.1-300"


def guide() -> dict[str, dict]:
    """The guide's rows by the library name of their size (`25x25x2.0SHS`, `33.7x3.2CHS`)."""
    lines = [l for l in PAG.read_text().splitlines() if l.strip() and not l.startswith("#")]
    out = {}
    for r in csv.DictReader(lines):
        nums = r["size"].split("x")
        if r["family"] == "CHS":
            name = f"{float(nums[0]):.1f}x{float(nums[1]):.1f}CHS"
        else:
            name = f"{nums[0]}x{nums[1]}x{float(nums[2]):.1f}{r['family']}"
        out[name] = r
    return out


GUIDE = guide()

# Published masses that are wrong in their source: the name and why (also in SOURCES.md).
SKIP_MASS = {
    "10SQ": "Liberty lists 0.790 kg/m; a 10 mm square is 100 mm^2, 0.785 kg/m at 7850 kg/m^3.",
}


def pipe_rows(path: Path) -> list[dict]:
    """Rows from a transcribed pipe table: one line per size and schedule. The file's name is its source id."""
    lines = [l for l in path.read_text().splitlines() if l.strip() and not l.startswith("#")]
    return [
        {
            "family": "PIPE", "category": "Schedule Pipe", "name": f"DN{r['dn']}SCH{r['schedule']}", "kind": "round_tube",
            "dims": {"diameter": r["od_mm"], "wall": r["wall_mm"]}, "mass": r["kg_m"],
            "source": path.stem, "nps": r["nps"], "sch": r["schedule"],
        }
        for r in csv.DictReader(lines)
    ]


def stock(r: dict) -> str | None:
    """A standard length from Liberty's Table 2 (HRSSP 9th ed.), not one listed only by enquiry."""
    f, n = r["family"], r["name"]
    if f in ("UB", "UC", "PFC"):
        return "12 m"
    if f == "EA":
        leg = int(n.split("x")[0])
        return "12 m" if leg >= 90 else ("9 m" if leg >= 50 else None)
    if f == "UA":
        return "12 m" if n.startswith(("150x100", "150x90")) else None
    if f in ("FL", "RB", "SQ"):
        return "6 m"
    if f in ("SHS", "RHS", "CHS") and (g := GUIDE.get(r.get("size_name", n))):
        return f"{min(float(x) for x in g['lengths_m'].split(';')):g} m"
    return None


# Carbon steel's density, for every grade here (g/cm3).
STEEL_DENSITY = 7.85


def grade(r: dict) -> str | None:
    """The grade a profile is made in, as its description prints it: its SolidCraft material.
    Schedule pipe has none (ASME B36.10 gives sizes, not a grade)."""
    f = r["family"]
    if f in ("SHS", "RHS", "CHS"):
        return "AS/NZS 1163 " + "/".join(sorted({g for g in r.get("grades", [r.get("grade")]) if g}))
    if f == "PIPE":
        return None
    return HOT_ROLLED


def describe(r: dict) -> str:
    f, d, m = r["family"], r["dims"], r["mass_text"]
    grades = "/".join(sorted({g for g in r.get("grades", [r.get("grade")]) if g}))
    if f in ("UB", "UC"):
        series, mass = re.match(r"(\d+)" + f + r"(.*)", r["name"]).groups()
        return f"{series} {f} {mass}, {HOT_ROLLED}"
    if f == "PFC":
        return f"{d['height']} x {d['width']} PFC, {HOT_ROLLED}, {m} kg/m"
    if f in ("EA", "UA"):
        a, b, nom = re.match(r"(\d+)x(\d+)x(\d+)", r["name"]).groups()
        return f"{a} x {b} x {nom} {f} ({d['thickness']} mm actual), {HOT_ROLLED}, {m} kg/m"
    if f in ("SHS", "RHS"):
        return f"{d['height']} x {d['width']} x {d['wall']} {f}, AS/NZS 1163 {grades}, {m} kg/m"
    if f == "CHS":
        if pipe := r.get("pipe"):
            return f"{pipe['dn']}NB {PIPE_CLASS[pipe['class']][1]} pipe, {d['diameter']} x {d['wall']} CHS, AS/NZS 1163 {grades}, {m} kg/m"
        return f"{d['diameter']} x {d['wall']} CHS, AS/NZS 1163 {grades}, {m} kg/m"
    if f == "FL":
        return f"{d['width']} x {d['height']} flat bar, {HOT_ROLLED}, {m} kg/m"
    if f == "SQ":
        return f"{d['width']} square bar, {HOT_ROLLED}" + ("" if r["name"] in SKIP_MASS else f", {m} kg/m")
    if f == "RB":
        return f"{d['diameter']} round bar, {HOT_ROLLED}, {m} kg/m"
    if f == "PIPE":
        dn = r["name"][2:].split("SCH")[0]
        return f"DN{dn} (NPS {r['nps']}) Schedule {r['sch']} pipe, ASME B36.10, {d['diameter']} x {d['wall']}" + (f", {m} kg/m" if m else "")
    return r["name"]


def apply_rules(r: dict, notes: list[str]) -> None:
    r["name"] = r["name"].replace(" ", "")
    r["mass_text"] = r.get("mass", "")
    r["size_name"] = r["name"]
    if r["family"] == "CHS" and (g := GUIDE.get(r["name"])) and g["dn"]:
        r["pipe"] = g
        r["name"] = f"{g['dn']}NB-{PIPE_CLASS[g['class']][0]}-PIPE"
    if r["family"] in ("UB", "UC"):
        r["mass"] = ""
    if r["name"] in SKIP_MASS:
        notes.append(f"`{r['name']}`: {SKIP_MASS[r['name']]} Its mass is not checked.")
        r["mass"] = ""
    if r["kind"] == "angle" and float(r["dims"]["toe_radius"]) > float(r["dims"]["thickness"]):
        notes.append(
            f"`{r['name']}`: a {r['dims']['toe_radius']} mm toe radius on a {r['dims']['thickness']} mm leg; "
            f"SolidCraft takes at most the thickness, so it is {r['dims']['thickness']} mm and only the mass is checked."
        )
        r["dims"]["toe_radius"] = r["dims"]["thickness"]
        r["area"] = ""


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("rows", nargs="?", help="rows JSON from extract_catalogues.py")
    ap.add_argument("--pipe", action="append", default=[], help="a transcribed schedule pipe CSV (repeatable)")
    ap.add_argument("--only", action="append", default=[], help="write only this category (repeatable)")
    ap.add_argument("--prune", action="store_true", help="delete files the rows no longer list, in the categories written")
    a = ap.parse_args(argv)
    rows = json.loads(Path(a.rows).read_text()) if a.rows else []
    for p in a.pipe:
        rows += pipe_rows(Path(p))
    if a.only:
        rows = [r for r in rows if r["category"] in a.only]
    if not rows:
        print("no rows to write")
        return 1

    notes: list[str] = []
    for r in rows:
        apply_rules(r, notes)
    names = [r["name"] for r in rows]
    if len(names) != len(set(names)):
        dup = sorted({n for n in names if names.count(n) > 1})
        print(f"error: names written twice: {', '.join(dup)}")
        return 1

    published = {}
    if PUBLISHED.exists():
        with PUBLISHED.open(newline="") as f:
            published = {row["name"]: row for row in csv.DictReader(f)}

    written: dict[str, set[str]] = {}
    for r in rows:
        entry = {
            "name": r["name"],
            "category": [r["category"]],
            "section": {"source": "built_in", "profile": {"kind": r["kind"], **{k: f"{v} mm" for k, v in r["dims"].items()}}},
            "description": describe(r),
        }
        if s := stock(r):
            entry["stock_length"] = s
        if g := grade(r):
            entry["material"] = g
        doc = {"format": "solidcraft-frame-profiles/1", "profiles": [entry]}
        if g:
            doc["materials"] = [{"name": g, "density_g_cm3": STEEL_DENSITY}]
        folder = PROFILES / r["category"]
        folder.mkdir(parents=True, exist_ok=True)
        text = json.dumps(doc, indent=2) + "\n"
        (folder / f"{r['name']}.json").write_text(text)
        published[r["name"]] = {"name": r["name"], "source": r["source"], "mass_kg_m": r.get("mass", ""), "area_mm2": r.get("area", "")}
        written.setdefault(r["category"], set()).add(r["name"])

    if a.prune:
        for cat, keep in written.items():
            for path in (PROFILES / cat).glob("*.json"):
                if path.stem not in keep:
                    print(f"removed {path.relative_to(ROOT)}")
                    path.unlink()
                    published.pop(path.stem, None)

    with PUBLISHED.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=HEADER, lineterminator="\n")
        w.writeheader()
        for name in sorted(published, key=lambda n: (published[n]["source"], n)):
            w.writerow({k: published[name].get(k, "") for k in HEADER})

    for cat, keep in sorted(written.items()):
        print(f"{cat}: {len(keep)} written")
    for n in notes:
        print(f"note for SOURCES.md: {n}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
