#!/usr/bin/env python3
"""Check every profile in this library and report its section properties.

For each profile file under ``profiles/`` this script:

1. checks the file is a SolidCraft frame profile file (``solidcraft-frame-profiles/1``) whose
   section is one of SolidCraft's built-in kinds, with only the dimensions that kind takes,
   each a positive length in millimetres, and whose shape is possible (a flange no thicker than
   half the depth, radii that fit, and so on);
2. builds the section's exact outline (straight lines and circular arcs, the root and toe
   radii included) and computes its properties from it by Green's theorem: area, centroid,
   second moments of area and elastic section moduli about the centroidal axes, and mass per
   metre at 7850 kg/m^3;
3. compares the mass, and the gross area where the source gives one, with the published figures
   in ``check/published.csv``, and fails when they disagree by more than the published figure's
   rounding allows.

The properties are computed here from the dimensions, never copied, so a mistyped dimension
shows up as a mismatch with the published mass. Run with ``--table`` to print every profile's
properties, or ``--write`` to also write them to ``properties.csv``.

Standard library only: run it with ``python3 check/check_profiles.py``.
"""

from __future__ import annotations

import csv
import json
import math
import re
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROFILES = ROOT / "profiles"
# Carbon steel, every grade here (g/cm3).
STEEL_DENSITY = 7.85
PUBLISHED = ROOT / "check" / "published.csv"
DENSITY = 7850.0  # kg/m^3, structural steel

# The built-in kinds SolidCraft has, with the dimensions each requires and may take.
KINDS = {
    "bar": ({"width", "height"}, {"corner_radius"}),
    "round_bar": ({"diameter"}, set()),
    "rect_tube": ({"width", "height", "wall"}, {"outer_radius", "inner_radius"}),
    "round_tube": ({"diameter", "wall"}, set()),
    "angle": ({"width", "height", "thickness"}, {"root_radius", "toe_radius"}),
    "channel": ({"height", "width", "web", "flange"}, {"root_radius", "toe_radius", "flange_slope"}),
    "i_beam": ({"height", "width", "web", "flange"}, {"root_radius"}),
}

# 24-point Gauss-Legendre nodes and weights on [-1, 1]: exact for the line integrals of a
# polygon's moments (polynomials of degree 3 at most) and good to rounding error on an arc.
_GL_N = 24


def _gauss_legendre(n: int) -> list[tuple[float, float]]:
    out = []
    for i in range(1, n + 1):
        x = math.cos(math.pi * (i - 0.25) / (n + 0.5))
        for _ in range(100):
            p0, p1 = 1.0, x
            for k in range(2, n + 1):
                p0, p1 = p1, ((2 * k - 1) * x * p1 - (k - 1) * p0) / k
            dp = n * (x * p1 - p0) / (x * x - 1)
            dx = p1 / dp
            x -= dx
            if abs(dx) < 1e-16:
                break
        out.append((x, 2 / ((1 - x * x) * dp * dp)))
    return out


GL = _gauss_legendre(_GL_N)


class BadProfile(Exception):
    """A profile file that is not a valid, possible section."""


# An outline is a closed list of pieces: ("line", (x0, y0), (x1, y1)) or
# ("arc", (cx, cy), r, t0, t1), the arc running from angle t0 to t1 (radians).
Piece = tuple


def _point(piece: Piece, s: float) -> tuple[float, float, float, float]:
    """The point at parameter s in [0, 1] along a piece, and its derivative."""
    if piece[0] == "line":
        (x0, y0), (x1, y1) = piece[1], piece[2]
        return x0 + (x1 - x0) * s, y0 + (y1 - y0) * s, x1 - x0, y1 - y0
    _, (cx, cy), r, t0, t1 = piece
    t = t0 + (t1 - t0) * s
    dt = t1 - t0
    return cx + r * math.cos(t), cy + r * math.sin(t), -r * math.sin(t) * dt, r * math.cos(t) * dt


def moments(loops: list[list[Piece]]) -> tuple[float, float, float, float, float, float]:
    """Area and first and second moments of the region the loops bound (anticlockwise loops
    add, clockwise ones take away): A, Sx = ∫x, Sy = ∫y, Ixx = ∫x², Iyy = ∫y², Ixy = ∫xy."""
    a = sx = sy = xx = yy = xy = 0.0
    for loop in loops:
        for piece in loop:
            for node, weight in GL:
                s = (node + 1) / 2
                w = weight / 2
                x, y, dx, dy = _point(piece, s)
                a += w * (x * dy - y * dx) / 2
                sx += w * x * x * dy / 2
                sy += w * -y * y * dx / 2
                xx += w * x ** 3 * dy / 3
                yy += w * -(y ** 3) * dx / 3
                xy += w * x * x * y * dy / 2
    return a, sx, sy, xx, yy, xy


def bounds(loops: list[list[Piece]]) -> tuple[float, float, float, float]:
    """The outline's extent (from its pieces' ends and its arcs' sampled points)."""
    xs, ys = [], []
    for loop in loops:
        for piece in loop:
            for k in range(65):
                x, y, _, _ = _point(piece, k / 64)
                xs.append(x)
                ys.append(y)
    return min(xs), max(xs), min(ys), max(ys)


def _arc(c, r, t0, t1) -> Piece:
    return ("arc", c, r, math.radians(t0), math.radians(t1))


def _chain(points_and_arcs) -> list[Piece]:
    """A closed loop through corner points, each a point or an arc (whose ends join on)."""
    pieces: list[Piece] = []
    ends = []
    for item in points_and_arcs:
        if item[0] == "arc":
            s = _point(item, 0)[:2]
            e = _point(item, 1)[:2]
            ends.append((s, e, item))
        else:
            ends.append((item, item, None))
    for i, (start, end, arc) in enumerate(ends):
        if arc is not None:
            pieces.append(arc)
        nxt = ends[(i + 1) % len(ends)][0]
        if math.dist(end, nxt) > 1e-12:
            pieces.append(("line", end, nxt))
    return pieces


def rounded_rect(b: float, d: float, r: float, cw: bool = False) -> list[Piece]:
    """A b x d rectangle centred on the origin, corners rounded by r."""
    hb, hd = b / 2, d / 2
    if r <= 0:
        pts = [(-hb, -hd), (hb, -hd), (hb, hd), (-hb, hd)]
        loop = _chain(pts)
    else:
        loop = _chain([
            _arc((hb - r, -hd + r), r, -90, 0),
            _arc((hb - r, hd - r), r, 0, 90),
            _arc((-hb + r, hd - r), r, 90, 180),
            _arc((-hb + r, -hd + r), r, 180, 270),
        ])
    return _reverse(loop) if cw else loop


def circle(diameter: float, cw: bool = False) -> list[Piece]:
    r = diameter / 2
    loop = [("arc", (0.0, 0.0), r, 0.0, 2 * math.pi)]
    return _reverse(loop) if cw else loop


def _reverse(loop: list[Piece]) -> list[Piece]:
    out = []
    for piece in reversed(loop):
        if piece[0] == "line":
            out.append(("line", piece[2], piece[1]))
        else:
            _, c, r, t0, t1 = piece
            out.append(("arc", c, r, t1, t0))
    return out


@dataclass
class Section:
    kind: str
    dims: dict[str, float]
    loops: list[list[Piece]]


_LENGTH = re.compile(r"^\s*([0-9]*\.?[0-9]+)\s*(mm)?\s*$")


def length(value, key: str) -> float:
    """A dimension as millimetres: a number, or text such as "12 mm" (bare numbers are mm)."""
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        v = float(value)
    elif isinstance(value, str) and (m := _LENGTH.match(value)):
        v = float(m.group(1))
    else:
        raise BadProfile(f"`{key}` must be a length in millimetres, such as \"12 mm\", not {value!r}")
    if not (math.isfinite(v) and v > 0):
        raise BadProfile(f"`{key}` must be a positive length, not {value!r}")
    return v


def section(profile: dict) -> Section:
    kind = profile.get("kind")
    if kind not in KINDS:
        raise BadProfile(f"unknown kind {kind!r}: SolidCraft's built-in kinds are {', '.join(sorted(KINDS))}")
    required, optional = KINDS[kind]
    keys = set(profile) - {"kind"}
    if missing := required - keys:
        raise BadProfile(f"a {kind} needs {', '.join(sorted(missing))}")
    if unknown := keys - required - optional:
        raise BadProfile(f"a {kind} takes no {', '.join(sorted(unknown))} (SolidCraft refuses unknown fields)")
    if kind == "channel" and "flange_slope" in profile:
        raise BadProfile("taper flange channels are not checked yet: add their outline to check_profiles.py first")
    dims = {k: length(profile[k], k) for k in keys}
    return Section(kind, dims, outline(kind, dims))


def outline(kind: str, d: dict[str, float]) -> list[list[Piece]]:
    """The section's exact outline as SolidCraft builds it (radii default as SolidCraft's do)."""
    if kind == "bar":
        b, h = d["width"], d["height"]
        r = d.get("corner_radius", 0.0)
        if 2 * r > min(b, h):
            raise BadProfile("the corner radius is more than half the bar's width or height")
        return [rounded_rect(b, h, r)]
    if kind == "round_bar":
        return [circle(d["diameter"])]
    if kind == "round_tube":
        D, t = d["diameter"], d["wall"]
        if 2 * t >= D:
            raise BadProfile("the wall is at least half the diameter")
        return [circle(D), circle(D - 2 * t, cw=True)]
    if kind == "rect_tube":
        b, h, t = d["width"], d["height"], d["wall"]
        ro = d.get("outer_radius", 2 * t)
        ri = d.get("inner_radius", max(ro - t, 0.0))
        if 2 * t >= min(b, h):
            raise BadProfile("the wall is at least half the width or height")
        if 2 * ro > min(b, h) or 2 * ri > min(b, h) - 2 * t:
            raise BadProfile("a corner radius doesn't fit the tube")
        return [rounded_rect(b, h, ro), rounded_rect(b - 2 * t, h - 2 * t, ri, cw=True)]
    if kind == "angle":
        w, h, t = d["width"], d["height"], d["thickness"]
        r = d.get("root_radius", t)
        rt = d.get("toe_radius", t / 2)
        if t >= min(w, h):
            raise BadProfile("the thickness is at least a leg's length")
        if r + rt > min(w, h) - t or rt > t:
            raise BadProfile("the root and toe radii don't fit the legs")
        pts = [(0.0, 0.0), (w, 0.0)]
        pts.append(_arc((w - rt, t - rt), rt, 0, 90) if rt > 0 else (w, t))
        pts.append(_arc((t + r, t + r), r, 270, 180) if r > 0 else (t, t))
        pts.append(_arc((t - rt, h - rt), rt, 0, 90) if rt > 0 else (t, h))
        pts.append((0.0, h))
        return [_chain(pts)]
    if kind == "channel":
        h, b, tw, tf = d["height"], d["width"], d["web"], d["flange"]
        r = d.get("root_radius", tw)
        rt = d.get("toe_radius", 0.0)
        if 2 * tf >= h or tw >= b:
            raise BadProfile("the flanges or the web are too thick for the channel")
        if r + rt > b - tw or 2 * r > h - 2 * tf or rt > tf:
            raise BadProfile("the root and toe radii don't fit the channel")
        pts = [(0.0, 0.0), (b, 0.0)]
        pts.append(_arc((b - rt, tf - rt), rt, 0, 90) if rt > 0 else (b, tf))
        pts.append(_arc((tw + r, tf + r), r, 270, 180) if r > 0 else (tw, tf))
        pts.append(_arc((tw + r, h - tf - r), r, 180, 90) if r > 0 else (tw, h - tf))
        pts.append(_arc((b - rt, h - tf + rt), rt, 270, 360) if rt > 0 else (b, h - tf))
        pts += [(b, h), (0.0, h)]
        return [_chain(pts)]
    if kind == "i_beam":
        h, b, tw, tf = d["height"], d["width"], d["web"], d["flange"]
        r = d.get("root_radius", tw)
        x0, x1 = (b - tw) / 2, (b + tw) / 2
        if 2 * tf >= h or tw >= b:
            raise BadProfile("the flanges or the web are too thick for the beam")
        if r > (b - tw) / 2 or 2 * r > h - 2 * tf:
            raise BadProfile("the root radius doesn't fit the beam")
        pts = [(0.0, 0.0), (b, 0.0), (b, tf)]
        pts.append(_arc((x1 + r, tf + r), r, 270, 180) if r > 0 else (x1, tf))
        pts.append(_arc((x1 + r, h - tf - r), r, 180, 90) if r > 0 else (x1, h - tf))
        pts += [(b, h - tf), (b, h), (0.0, h), (0.0, h - tf)]
        pts.append(_arc((x0 - r, h - tf - r), r, 90, 0) if r > 0 else (x0, h - tf))
        pts.append(_arc((x0 - r, tf + r), r, 360, 270) if r > 0 else (x0, tf))
        pts.append((0.0, tf))
        return [_chain(pts)]
    raise BadProfile(f"no outline for {kind}")


@dataclass
class Properties:
    area: float  # mm^2
    mass: float  # kg/m
    cx: float  # mm, from the outline's own origin (SolidCraft's profile origin)
    cy: float
    ix: float  # mm^4, about the centroidal axis parallel to x
    iy: float  # mm^4, about the centroidal axis parallel to y
    zx: float  # mm^3, Ix over the farthest fibre in y
    zy: float  # mm^3, Iy over the farthest fibre in x


def properties(sec: Section) -> Properties:
    a, sx, sy, xx, yy, _ = moments(sec.loops)
    if not a > 0:
        raise BadProfile("the outline has no area (check its dimensions)")
    cx, cy = sx / a, sy / a
    iy = xx - a * cx * cx
    ix = yy - a * cy * cy
    x0, x1, y0, y1 = bounds(sec.loops)
    return Properties(
        area=a,
        mass=a * 1e-6 * DENSITY,
        cx=cx,
        cy=cy,
        ix=ix,
        iy=iy,
        zx=ix / max(y1 - cy, cy - y0),
        zy=iy / max(x1 - cx, cx - x0),
    )


def published() -> dict[str, dict[str, str]]:
    if not PUBLISHED.exists():
        return {}
    with PUBLISHED.open(newline="") as f:
        return {row["name"]: row for row in csv.DictReader(f)}


def _decimals(text: str) -> int:
    return len(text.split(".", 1)[1]) if "." in text else 0


def check_file(path: Path, pub: dict, seen: dict) -> tuple[list[tuple[str, Properties]], list[str]]:
    errors = []
    rows = []
    rel = path.relative_to(ROOT)
    try:
        doc = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        return [], [f"{rel}: not readable JSON: {e}"]
    if doc.get("format") != "solidcraft-frame-profiles/1":
        errors.append(f"{rel}: `format` must be \"solidcraft-frame-profiles/1\"")
    folder = list(path.parent.relative_to(PROFILES).parts)
    if unknown := set(doc) - {"format", "profiles", "materials"}:
        errors.append(f"{rel}: a library file takes no {', '.join(sorted(unknown))}")
    materials = {}
    for m in doc.get("materials", []):
        name, density = m.get("name"), m.get("density_g_cm3")
        if set(m) != {"name", "density_g_cm3"} or not isinstance(name, str) or not name.strip():
            errors.append(f"{rel}: a material is a `name` and a `density_g_cm3`, nothing else")
        elif name in materials:
            errors.append(f"{rel}: material `{name}` is listed twice")
        elif density != STEEL_DENSITY:
            errors.append(f"{rel}: material `{name}` must have steel's density, {STEEL_DENSITY} g/cm3, not {density}")
        else:
            materials[name] = density
    used = set()
    for p in doc.get("profiles", []):
        if (grade := p.get("material")) is not None:
            used.add(grade)
            if grade not in p.get("description", ""):
                errors.append(f"{rel} `{p.get('name', '?')}`: its material `{grade}` must be the grade its description prints")
            if grade not in materials:
                errors.append(f"{rel} `{p.get('name', '?')}`: its material `{grade}` is not in the file's `materials`")
    if extra := set(materials) - used:
        errors.append(f"{rel}: no profile is made of {', '.join(sorted(extra))}")
    for p in doc.get("profiles", []):
        name = p.get("name", "?")
        where = f"{rel} `{name}`"
        if name in seen:
            errors.append(f"{where}: the name is also used by {seen[name]}")
        seen[name] = str(rel)
        if p.get("category") != folder:
            errors.append(f"{where}: `category` {p.get('category')} must match its folder {folder}")
        desc = p.get("description", "")
        if not desc or re.search(r"(^|,)\s*(kg/m|mm)\b", desc) or "  " in desc:
            errors.append(f"{where}: the description {desc!r} is empty or has an empty figure")
        s = p.get("section", {})
        if s.get("source") != "built_in":
            errors.append(f"{where}: the section must be a built-in kind (`source`: \"built_in\")")
            continue
        try:
            props = properties(section(s.get("profile", {})))
        except BadProfile as e:
            errors.append(f"{where}: {e}")
            continue
        rows.append((name, props))
        if name in pub and (text := pub[name].get("area_mm2", "").strip()):
            want = float(text)
            # Published to three significant figures: half a unit in the third.
            allow = max(0.5 * 10 ** (math.floor(math.log10(want)) - 2), 0.5)
            if abs(props.area - want) > allow:
                errors.append(
                    f"{where}: area {props.area:.1f} mm^2 from its dimensions, published {text} mm^2 "
                    f"({pub[name]['source']}): check the dimensions"
                )
        if name in pub and pub[name].get("mass_kg_m", "").strip():
            text = pub[name]["mass_kg_m"].strip()
            want = float(text)
            # Half a unit in the last place the figure was published to, and at least 0.5 %.
            allow = max(0.5 * 10 ** -_decimals(text), 0.005 * want)
            if abs(props.mass - want) > allow:
                errors.append(
                    f"{where}: mass {props.mass:.3f} kg/m from its dimensions, published {text} kg/m "
                    f"({pub[name]['source']}): check the dimensions"
                )
    return rows, errors


def main(argv: list[str]) -> int:
    pub = published()
    seen: dict[str, str] = {}
    all_rows, errors = [], []
    files = sorted(PROFILES.rglob("*.json"))
    if not files:
        print("no profile files under profiles/")
        return 1
    for path in files:
        rows, errs = check_file(path, pub, seen)
        all_rows += rows
        errors += errs
    for name in sorted(set(pub) - set(seen)):
        errors.append(f"check/published.csv: `{name}` names no profile")
    if "--table" in argv or "--write" in argv:
        header = ["name", "area_mm2", "mass_kg_m", "cx_mm", "cy_mm", "Ix_1e6_mm4", "Iy_1e6_mm4", "Zx_1e3_mm3", "Zy_1e3_mm3"]
        table = [
            [n, f"{p.area:.1f}", f"{p.mass:.3f}", f"{p.cx:.2f}", f"{p.cy:.2f}", f"{p.ix / 1e6:.4f}", f"{p.iy / 1e6:.4f}", f"{p.zx / 1e3:.3f}", f"{p.zy / 1e3:.3f}"]
            for n, p in all_rows
        ]
        widths = [max(len(r[i]) for r in [header] + table) for i in range(len(header))]
        for r in [header] + table:
            print("  ".join(c.rjust(w) for c, w in zip(r, widths)))
        if "--write" in argv:
            with (ROOT / "properties.csv").open("w", newline="") as f:
                csv.writer(f).writerows([header] + table)
    for e in errors:
        print(f"error: {e}")
    masses = sum(1 for n, _ in all_rows if pub.get(n, {}).get("mass_kg_m", "").strip())
    areas = sum(1 for n, _ in all_rows if pub.get(n, {}).get("area_mm2", "").strip())
    unchecked = [n for n, _ in all_rows if not (pub.get(n, {}).get("mass_kg_m", "").strip() or pub.get(n, {}).get("area_mm2", "").strip())]
    print(f"{len(all_rows)} profiles: {masses} checked against a published mass, {areas} against a published area, {len(unchecked)} against neither{': ' + ', '.join(unchecked) if unchecked else ''}; {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
