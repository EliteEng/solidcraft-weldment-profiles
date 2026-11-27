# SolidCraft weldment profiles

A library of standard steel sections for [SolidCraft](https://github.com/tangency-labs/solidcraft)'s
Frame Member: each profile built from its defining dimensions, cited to its source, and checked.

Every profile is a SolidCraft frame profile file that uses one of SolidCraft's built-in section
kinds, so it builds the exact section (root and toe radii included) and SolidCraft works out its
mass and properties from that shape. A checker in this repository computes each section's
properties independently from the same dimensions and compares its mass with the published
figure, so a mistyped dimension shows up before anyone builds a frame from it.

## What's here

| Folder | Sections | Standard | Status |
|---|---|---|---|
| `profiles/Parallel Flange Channel` | 75 to 380 PFC | AS/NZS 3679.1 | 10 sizes, masses checked |

Planned next, as their sources are added (see [SOURCES.md](SOURCES.md)):

- AS/NZS 3679.1 hot rolled: universal beams and columns (UB, UC), equal and unequal angles (EA, UA),
  taper flange beams (TFB, once SolidCraft's I beam takes a flange slope)
- AS/NZS 1163 hollow sections: square, rectangular and circular (SHS, RHS, CHS)
- Flat bar, square bar and round bar
- Schedule pipe (nominal bore sizes by schedule)
- Other countries' standard sizes later

Profile names follow the usual Australian designations (`200PFC`, `150x90x8UA`, `100x100x5SHS`).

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
