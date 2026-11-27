---
name: weldment-profiles
description: Use when adding, correcting, researching, importing or checking sections in the SolidCraft weldment profile library (this repository) - a new size or family, a new catalogue edition, another country's sizes, a failing check, the README list, or confirming a section is right.
---

# Working on the weldment profile library

This repository is a library of standard steel sections for SolidCraft's Frame Member. A
fabricator picks `150PFC` and builds with it without looking anything up, so **every dimension
must be exactly the source's**. A wrong radius or thickness gives wrong members, wrong cut lists
and wrong masses, quietly. Accuracy outranks everything else here, speed included.

Read before changing anything:
- [docs/format.md](../../../docs/format.md): the file, the kinds and their dimensions, names,
  categories, descriptions, stock lengths.
- [docs/maintaining.md](../../../docs/maintaining.md): sources, the import tools, the workflow.
- [docs/checking.md](../../../docs/checking.md): what the checks prove and how to read a failure.
- [SOURCES.md](../../../SOURCES.md): every source, the reading rules and every departure.

## Hard rules

- **Never enter a dimension from memory**, from "typical" values, or by leaving it to SolidCraft's
  defaults. Every number comes from a source listed in SOURCES.md, read from its own columns. If
  you can't find a source, stop and say so; don't fill the gap.
- **Write every radius the source gives.** Hollow sections take their corner radii from the
  AS/NZS 1163 rule (t ≤ 3.0 mm: 2.0t outer, 1.0t inner; thicker: 2.5t, 1.5t), written into each file.
- **Never change a published figure to make a check pass.** A mismatch means a dimension is
  wrong, or the source is (then leave that figure empty, record it in `SKIP_MASS` and SOURCES.md
  with the numbers).
- **Record every departure** from a source in SOURCES.md, with the numbers.
- **Don't commit catalogues** or other publishers' documents: download them outside the repository.
  The repository keeps the numbers.
- **Don't add a family SolidCraft can't build** (taper flange beams: no kind, and Rob has ruled
  them out as unstocked). A new shape needs a SolidCraft change first, then a checker outline and a
  closed-form test.
- Ask before downloading a file, and before anything public beyond pushing to this repository
  (issues, comments on other repositories).

## The workflow

1. Find the source (mill catalogue first: it gives the radii). Add it to SOURCES.md with an id.
2. Extract: `tools/extract_catalogues.py` for the catalogues it knows (check its per-family counts
   against the tables and resolve every `DIFFERS`), a CSV in `tools/transcribed/` for a short table,
   or edit a single file by hand.
3. Generate: `python3 tools/generate_profiles.py rows.json [--pipe ...] [--only "<Category>"] [--prune]`.
   It writes the files and `check/published.csv` rows and prints notes for SOURCES.md.
4. Check, and read every failure:
   ```bash
   python3 check/test_check_profiles.py
   python3 check/check_profiles.py --table
   ```
   The last line must say 0 errors, and name any section checked against neither a mass nor an area
   (each needs a reason in SOURCES.md).
5. Refresh the README list: `python3 tools/readme_list.py` (CI runs `--check`).
6. Read the diff yourself: `git diff --stat`, then a sample of changed files in full. A mass check
   can't see a 1 mm radius error, so the diff is the last line of defence.
7. Commit with a message saying what was added, from which source, and what the checks found.
   Push; CI repeats the checks.

## Things learned the hard way

- A merchant's size list had a 15 mm root radius for 300PFC and 380PFC; the mill's table says
  14 mm. The mass matched either way. Take radii from the mill's table.
- A UB's or UC's kg/m is a nominal designation, up to about 1 % off its real mass: check UB/UC
  against the published gross area instead (the generator leaves their mass empty).
- Angles are named by nominal thickness (`100x100x10EA`) but built at the actual one (9.5 mm).
- SolidCraft refuses a toe radius larger than the thickness (`75x75x5EA` is published with 5.0 on
  4.6): take the thickness, drop the area check, and record it.
- Catalogue text from `pdftotext -layout` runs tables into each other, repeats designations in
  later capacity tables, and sometimes moves a row's numbers to another line. Every parse stops at
  the next table title, and every count is compared with the table.
- The README's descriptions once read "AS/NZS 3679.1,  kg/m" because a figure was blanked before
  the description was written. The checker now refuses an empty figure in a description.

## Confirming in SolidCraft

After a batch of changes, confirm the library in SolidCraft itself (docs/checking.md,
"Confirming in SolidCraft"): run `tools/solidcraft/confirm_library.rs` inside a SolidCraft checkout
(pasted temporarily, removed afterwards), then `tools/compare_solidcraft.py` on its report, and,
with the catalogues' text, `tools/compare_published_ix.py`. Add a row to the Confirmations table
in docs/checking.md with the date, the SolidCraft commit and the result.
