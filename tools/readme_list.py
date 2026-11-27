#!/usr/bin/env python3
"""Write the list of every section in the library into README.md, or check it is current.

    python3 tools/readme_list.py           # rewrite the list between the markers in README.md
    python3 tools/readme_list.py --check   # fail if README.md's list differs from the profiles

The list sits between ``<!-- library-list:start -->`` and ``<!-- library-list:end -->``: a summary
table, then one collapsible table per category giving each section's name, its description, its
mass per metre computed from its dimensions (check/check_profiles.py) and its stock length.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "check"))
import check_profiles as c  # noqa: E402

ROOT = c.ROOT
README = ROOT / "README.md"
START, END = "<!-- library-list:start -->", "<!-- library-list:end -->"

# Categories in the order a fabricator reaches for them; any other category follows, sorted.
ORDER = [
    "Universal Beam", "Universal Column", "Parallel Flange Channel", "Equal Angle", "Unequal Angle",
    "Square Hollow Section", "Rectangular Hollow Section", "Circular Hollow Section",
    "Flat Bar", "Square Bar", "Round Bar", "Schedule Pipe",
]


def size_key(name: str) -> list[float]:
    """Sort by the numbers in a name: 50x6FL before 100x6FL, DN15 before DN100."""
    return [float(x) for x in re.findall(r"\d+(?:\.\d+)?", name)]


def entries() -> dict[str, list[tuple[str, str, float, str]]]:
    out: dict[str, list[tuple[str, str, float, str]]] = {}
    for path in sorted(c.PROFILES.rglob("*.json")):
        doc = json.loads(path.read_text(encoding="utf-8"))
        for p in doc.get("profiles", []):
            cat = " / ".join(p.get("category", ["?"]))
            mass = c.properties(c.section(p["section"]["profile"])).mass
            out.setdefault(cat, []).append((p["name"], p.get("description", ""), mass, p.get("stock_length", "")))
    for rows in out.values():
        rows.sort(key=lambda r: size_key(r[0]))
    return out


def render() -> str:
    data = entries()
    cats = [k for k in ORDER if k in data] + sorted(k for k in data if k not in ORDER)
    total = sum(len(v) for v in data.values())
    lines = [START, "", f"{total} sections in {len(cats)} categories. Masses are worked out from each section's dimensions at 7850 kg/m³.", ""]
    lines += ["| Category | Sections | Smallest | Largest |", "|---|---:|---|---|"]
    for cat in cats:
        rows = data[cat]
        lines.append(f"| {cat} | {len(rows)} | `{rows[0][0]}` | `{rows[-1][0]}` |")
    for cat in cats:
        lines += ["", f"<details><summary><b>{cat}</b> ({len(data[cat])})</summary>", "",
                  "| Name | Description | kg/m | Stock length |", "|---|---|---:|---|"]
        for name, desc, mass, stock in data[cat]:
            lines.append(f"| `{name}` | {desc} | {mass:.2f} | {stock} |")
        lines += ["", "</details>"]
    lines += ["", END]
    return "\n".join(lines)


def main(argv: list[str]) -> int:
    text = README.read_text(encoding="utf-8")
    if START not in text or END not in text:
        print(f"README.md needs the markers {START} and {END}")
        return 1
    new = text[: text.index(START)] + render() + text[text.index(END) + len(END):]
    if "--check" in argv:
        if new != text:
            print("README.md's section list is out of date: run python3 tools/readme_list.py")
            return 1
        print("README.md's section list is current")
        return 0
    README.write_text(new, encoding="utf-8")
    print("README.md's section list written")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
