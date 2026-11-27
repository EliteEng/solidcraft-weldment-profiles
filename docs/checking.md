# Checking the library

## The checks

```bash
python3 check/test_check_profiles.py     # the checker's maths
python3 check/check_profiles.py --table  # every profile
python3 tools/readme_list.py --check     # the README's list
```

CI (`.github/workflows/check.yml`) runs all three on every push and pull request.

### `check/test_check_profiles.py`

Tests the property maths against closed forms: a rectangle's `bh³/12`, a circle's `πd⁴/64`, a
tube's difference of circles, the `(4 − π)r²` a rounded corner takes away, an angle's root fillet
`r²(1 − π/4)` and the symmetry of an equal angle, a channel without radii as three rectangles, and
that bad profiles are refused. If these fail, nothing else the checker says can be trusted.

### `check/check_profiles.py`

For every file under `profiles/`:

1. **Format**: `solidcraft-frame-profiles/1`, a unique name, a category matching its folder, a
   built-in section, and a description with no empty figure.
2. **Kind and dimensions**: a known kind with exactly the dimensions it takes (SolidCraft refuses
   unknown fields), each a positive length in millimetres.
3. **A possible shape**, by SolidCraft's own limits: flanges thinner than half the depth, radii
   that fit, a toe radius no larger than the thickness, and so on (see [format.md](format.md)).
4. **Its properties**, from its exact outline: straight lines and circular arcs with the root and
   toe radii, integrated by Green's theorem (Gauss-Legendre quadrature, exact for the straight
   sides and good to rounding on the arcs). Area, mass per metre at 7850 kg/m³, centroid, second
   moments of area and elastic section moduli about the centroidal axes. `--table` prints them,
   `--write` also writes `properties.csv`.
5. **Against the source**: the mass against `check/published.csv`'s `mass_kg_m`, within half a unit
   in the last decimal the source printed and at least 0.5 %; the area against `area_mm2`, published
   to three significant figures, within half a unit in the third.

The last line says how many sections were checked against a mass, an area, or neither. Every
section should be checked against at least one; the ones that aren't are named, and SOURCES.md
must say why.

## What the checks prove, and what they don't

- **A mass or area match** proves the dimensions together give the published cross-section: a
  wrong thickness, width or depth shows up. It can't prove each dimension separately. A 1 mm
  error in a root radius changes a 300PFC's area by under 0.2 %, less than the published rounding:
  that is how the first PFCs went in with a 15 mm radius the catalogue gives as 14 mm. So the
  dimensions must come straight from the source's own columns, and the diff is read, not just the
  check's result.
- **The shape checks** prove SolidCraft will accept the profile (its limits are copied), not that
  SolidCraft's drawing matches the checker's outline exactly; the outline follows SolidCraft's
  construction (`Profile::region` in SolidCraft's `crates/doc/src/frame.rs`).
- **Nothing here checks a stock length** beyond its being a length: it comes from the source's
  standard length table.

## Reading a failure

| Message | Usual cause | Fix |
|---|---|---|
| `mass ... from its dimensions, published ...` | A dimension mistyped or read from the wrong column or row | Re-read the row in the source |
| `area ... from its dimensions, published ...` | Same; or a radius convention different from the source's | Re-read the row; for hollow sections check the wall rule (2.0t/2.5t) |
| A whole family off by the same small amount | The published figure is nominal (UB/UC kg/m), or a different density | Check against the area instead; say so in SOURCES.md |
| One published figure off, its dimensions certain | An error in the source (`10SQ`) | Leave that figure empty, add the name to `SKIP_MASS` in the generator, write it in SOURCES.md |
| `the root and toe radii don't fit` | A source radius larger than SolidCraft allows | Take the largest SolidCraft allows, check the area, write the departure in SOURCES.md |
| `category ... must match its folder` | A file moved or named in the wrong folder | Move it, or fix `category` |
| `README.md's section list is out of date` | Profiles changed without refreshing the list | `python3 tools/readme_list.py` |

Never change a published figure to make a check pass.

## Checking in SolidCraft

The checker copies SolidCraft's rules, but the real test is SolidCraft opening the files:

1. In a SolidCraft build with profile folders, add this repository's `profiles` folder
   (**Preferences > Tools > Frames > Profile folders > Add Folder…**). The folder's line shows how
   many profiles it read: it should be the README's total. A file SolidCraft can't read is left out
   of that count.
2. Draw a line, add a Frame Member and pick a few sections from different categories. Inspect each
   member's mass (its body's properties) against the README's kg/m for one metre of it.
3. For a fabricator's check, compare a member's section with the supplier's drawing: depth, flange,
   thicknesses, radii.
