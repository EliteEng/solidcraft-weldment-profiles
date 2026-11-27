# SolidCraft weldment profiles

A library of standard steel sections for [SolidCraft](https://github.com/tangency-labs/solidcraft)'s
Frame Member: each profile built from its defining dimensions, cited to its source, and checked.

Every profile is a SolidCraft frame profile file that uses one of SolidCraft's built-in section
kinds, so it builds the exact section (root and toe radii included) and SolidCraft works out its
mass and properties from that shape. A checker in this repository computes each section's
properties independently from the same dimensions and compares its mass and gross area with the published
figures, so a mistyped dimension shows up before anyone builds a frame from it.

## What's here

496 sections, each checked against its source's published mass or gross area:

| Folder | Sections | Standard | Count |
|---|---|---|---|
| `Universal Beam` | 150 UB to 610 UB | AS/NZS 3679.1 | 28 |
| `Universal Column` | 100 UC to 310 UC | AS/NZS 3679.1 | 13 |
| `Parallel Flange Channel` | 75 PFC to 380 PFC | AS/NZS 3679.1 | 10 |
| `Equal Angle` | 25 x 25 x 3 to 200 x 200 x 26 EA | AS/NZS 3679.1 | 46 |
| `Unequal Angle` | 65 x 50 x 5 to 150 x 100 x 12 UA | AS/NZS 3679.1 | 19 |
| `Square Hollow Section` | 20 x 20 to 400 x 400 SHS | AS/NZS 1163 | 90 |
| `Rectangular Hollow Section` | 50 x 20 to 400 x 300 RHS | AS/NZS 1163 | 89 |
| `Circular Hollow Section` | 26.9 to 508 CHS | AS/NZS 1163 | 73 |
| `Flat Bar` | 20 x 10 to 150 x 25 | AS/NZS 3679.1 | 66 |
| `Square Bar` | 10 to 40 | AS/NZS 3679.1 | 6 |
| `Round Bar` | 10 to 90 | AS/NZS 3679.1 | 26 |
| `Schedule Pipe` | DN15 to DN300, Schedules 40 and 80 | ASME B36.10 | 30 |

Names follow the usual Australian designations: `610UB125`, `310UC158`, `200PFC`,
`100x100x10EA`, `150x90x8UA`, `100x100x5.0SHS`, `150x50x3.0RHS`, `88.9x5.0CHS`, `50x6FL`,
`20SQ`, `20RB`, `DN50SCH40`. Taper flange beams are left out: they are rarely stocked now.

Other countries' standard sizes may follow.

## Using it in SolidCraft

Personal profile folders are part of SolidCraft's profile library work (frame profiles with
categories and placement points). Until that is in a SolidCraft release, use a build that has it.

1. Clone or download this repository.
2. In SolidCraft, open **Preferences > Tools > Frames > Profile folders** and choose
   **Add Folder…**. Pick this repository's `profiles` folder.
3. Frame Member now lists these profiles, grouped by their folders as categories.

Or copy the folders you want into your own profile folder
(`~/.local/share/solidcraft/frame-profiles` on Linux).

## Checking

```bash
python3 check/check_profiles.py --table
```

It checks every file (format, kind, dimensions, a possible shape), prints each section's area,
mass per metre (at 7850 kg/m³), centroid, second moments of area and elastic section moduli,
and fails if a mass disagrees with its published figure in `check/published.csv` by more than
that figure's rounding (and at least 0.5 %). `--write` also writes the table to `properties.csv`.
The checker's own maths is tested against closed forms:

```bash
python3 check/test_check_profiles.py
```

Both run on every push and pull request.

## Rules for the data

- **Dimensions are entered from a cited source**, listed in [SOURCES.md](SOURCES.md): a standard,
  or a mill or supplier catalogue. Never from memory.
- **Properties are computed, not copied.** The only published figure kept is each section's mass
  per metre (in `check/published.csv`, with its source), to check the dimensions against.
- One profile per file, in the folder of its category; `category` in the file matches the folder.

See [CONTRIBUTING.md](CONTRIBUTING.md) to add sections.

## Licence

[CC0 1.0](LICENSE): public domain. Use the profiles for anything, no credit needed. Check a
section against your supplier's current data before you rely on it for engineering.
