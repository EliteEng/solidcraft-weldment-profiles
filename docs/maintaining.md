# Maintaining the library

The library is only worth having if every number in it is right. Everything here serves that:
take each dimension from a named source, keep the published figures to check against, compute
the rest, and never paper over a mismatch.

## The workflow

1. **Find the source** (below) and add it to [SOURCES.md](../SOURCES.md) with an id.
2. **Get the numbers out of it**: the import tools for a catalogue they know, by hand for a short
   table (`tools/transcribed/`), or one file at a time for a single section.
3. **Write the profiles** with `tools/generate_profiles.py`, or by hand following
   [format.md](format.md).
4. **Record the published figures** in `check/published.csv` (the generator does this).
5. **Check**: `python3 check/check_profiles.py`, then read every failure (see
   [checking.md](checking.md)). Fix the dimension, not the figure.
6. **Write down any departure** from the source in SOURCES.md, with the numbers.
7. **Refresh the README's list**: `python3 tools/readme_list.py`.
8. **Read the diff** (`git diff --stat`, and a sample of files in full), commit, push. CI runs the
   checks again.

## Finding a source

In order of preference:

1. **The mill's own catalogue** (InfraBuild/Liberty for hot rolled sections and merchant bar,
   Austube Mills for hollow sections). It gives the radii, which a merchant's list often doesn't.
2. **The standard** (AS/NZS 3679.1, AS/NZS 1163, ASME B36.10), where you have a copy.
3. **A design reference built on the mill's data** (the ASI/Austube design capacity tables).
4. A merchant's size list, only for what the above don't give, and checked against one of them.

Use the newest edition you can find and record its edition and date. Prefer documents published by
the mill or the steel institute on their own site to copies on document-sharing sites.

Download catalogues into a scratch folder outside this repository, and don't commit them: the
repository keeps the numbers (facts), not the publishers' documents.

## The import tools

### `tools/extract_catalogues.py`

Reads the section tables out of the text of two catalogues:

```bash
pdftotext -layout Hot20Rolled20Cat_Edition9_2019.pdf hr.txt
pdftotext -layout atm_dct_sshs_aug13_.pdf dct.txt
python3 tools/extract_catalogues.py hr.txt dct.txt rows.json
```

It knows Liberty's *Hot Rolled and Structural Steel Products* 9th edition (Tables 3 to 5, 9, 11,
15, 19, 22) and ATM's *Design Capacity Tables for Structural Steel Hollow Sections* (2013, Tables
3.1-1 to 3.1-6). It prints a count per family and a `DIFFERS` line wherever one section appears in
two tables with different figures. Compare the counts with the tables, and look into every
`DIFFERS` before going on: each one so far was the parser reading the wrong line, not the
catalogue disagreeing with itself.

Things the layouts have done that the parser now handles, and a new edition may do again:
- a table running straight on into the next one (each parse stops at the next table's title);
- the design capacity tables after the section tables repeating the designations with other
  columns (the hollow section parse reads only the 3.1-x tables);
- a size line whose numbers slipped onto the line above, leaving the size alone on its line;
- several spaces between the wall thickness and `SHS`;
- a page-break character before a table title.

### `tools/transcribed/`

Short tables entered by hand, one CSV per source, with a comment naming the table and how it was
read: today InfraBuild's ASME B36.10 pipe chart and Atlas's Schedule 10 column. The file's name is
its source id in SOURCES.md. Enter by hand when a table is small or its layout too
broken to parse; the checker then verifies each row against its published mass like any other. A
source with no masses leaves `kg_m` empty; SOURCES.md must then say what checks those rows instead.

### `tools/generate_profiles.py`

Writes profile files and `check/published.csv` rows from rows (extracted or transcribed). It writes
only the sections it is given; `--only "<Category>"` narrows it, `--prune` also removes files in the
written categories that the rows no longer list. It applies the reading rules (UB/UC nominal kg/m,
toe radius at most the thickness, wrong published masses in `SKIP_MASS`, stock lengths) and prints
a note for each departure, for SOURCES.md.

Regenerating everything from the same catalogues must reproduce the committed files exactly:

```bash
python3 tools/extract_catalogues.py hr.txt dct.txt rows.json
python3 tools/generate_profiles.py rows.json --pipe tools/transcribed/infrabuild-pipe-charts-2022.csv \
  --pipe tools/transcribed/atlas-pipe-dimensions-2012.csv
git status --short profiles check   # nothing changed
```

## Adding a single section by hand

Copy a file of the same family, change the name and every dimension from the source, add its
`check/published.csv` row (`name,source,mass_kg_m,area_mm2`), run the checker. See
[CONTRIBUTING.md](../CONTRIBUTING.md).

## A new catalogue edition

1. Download it and extract its text.
2. Diff the new tables against the old ones by eye first: sizes added or withdrawn, changed radii,
   changed rounding (the 9th edition moved UB/UC depths and widths from three significant figures to
   one decimal place).
3. Update the parser where the layout moved, run it, and generate with `--prune` per category so
   withdrawn sizes go.
4. Every changed dimension shows in the diff: read them all. Update SOURCES.md's edition and date.

## A new family or another country's sizes

Write its name pattern, category and stock-length rule in [format.md](format.md) first. If its
shape needs a kind SolidCraft doesn't have (taper flanges on a beam, a lipped channel), it needs a
SolidCraft change first, then an outline in `check/check_profiles.py` with a closed-form test in
`check/test_check_profiles.py`, before any file.

## Releasing

There are no versions to bump: `main` is the library. Users who want a fixed copy can use a commit
or a tag; tag a release (`v2026.11`) when a batch of sections lands, and say in the tag message
what changed.
