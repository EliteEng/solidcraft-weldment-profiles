# Sources

Every profile's dimensions come from a source listed here, and every published figure in
`check/published.csv` names its source by id.

| Id | Source | Used for |
|---|---|---|
| `liberty-hrssp-9` | Liberty Steel (now InfraBuild), *Hot Rolled and Structural Steel Products*, 9th edition, October 2019. Tables 9, 11, 15, 19 and 22 (UB, UC, PFC, EA, UA: depth, widths, thicknesses, root and toe radii, mass, gross area) and Tables 3 to 5 (round, square and flat bar masses). Published on infrabuild.com. | Universal Beam, Universal Column, Parallel Flange Channel, Equal Angle, Unequal Angle, Round Bar, Square Bar, Flat Bar |
| `atm-dcths-2013` | Australian Tube Mills (now Austube Mills), *Design Capacity Tables for Structural Steel Hollow Sections*, August 2013. Tables 3.1-1 to 3.1-6 (dimensions, mass and gross area for each grade) and Section 3.2.1.2 / Figure 3.2 (corner radii to AS/NZS 1163). Published by the Australian Steel Institute on steel.org.au. | Square, Rectangular and Circular Hollow Section |
| `infrabuild-pipe-charts-2022` | InfraBuild, *Pipe and Fittings Data Charts*, October 2022: American Standard Steel Pipe ASME B36.10 (outside diameter, wall thickness and mass by schedule). Published on infrabuild.com. | Schedule Pipe |
| `austube-pag-2014` | Austube Mills, *Product Availability Guide, Pipe and Tube Structural Products*, effective 7 July 2014: the CHS pipe tables (nominal size and AS 1074 class, Extra Light to Extra Heavy) and the SHS and RHS tables (the standard lengths each size is packed in), transcribed in `tools/transcribed/austube-pag-2014.csv` by `tools/extract_pag.py`. Published in the Anti-Dumping Commission's public record (industry.gov.au). | Pipe names, hollow section stock lengths |
| `atlas-pipe-dimensions-2012` | Atlas Steels, *Nominal Dimensions of Pipe*, revised 24 January 2012: outside diameter and wall thickness by schedule, carbon steel to ASTM A106M and ASME B36.10M-2004, stainless to ASTM A312M and ASME B36.19M-2004. No masses. Published on atlassteels.com.au. | Schedule Pipe, Schedule 10 |

## How the sources are read

- **Hollow section corners** follow the DCT's Figure 3.2 (AS/NZS 1163): a wall of 3.0 mm or less
  has an outer corner radius of 2.0t and an inner one of 1.0t; a thicker wall 2.5t and 1.5t. Each
  profile states its radii.
- **UB and UC designations** carry a nominal kg/m, not the mass at 7850 kg/m³ (200UB29.8's gross
  area of 3820 mm² weighs 30.0 kg/m), so they are checked against their published gross area.
- **Angle names** use the nominal thickness as sold (`100x100x10EA`); the profile uses the actual
  thickness the table gives (9.5 mm).
- **Schedule pipe** (`tools/transcribed/infrabuild-pipe-charts-2022.csv`): DN15 to DN300 in
  Schedules 40 and 80, and DN100 to DN300 in Schedule 120 (ASME B36.10 has none smaller). Schedule 80
  is Extra Strong up to NPS 8 (the chart leaves those Schedule 80 cells to the Extra Strong column);
  Schedule 120 at NPS 12 is the chart's XXS, 25.4 mm. InfraBuild's chart has no Schedule 10 up to
  NPS 12.
- **Schedule 10 pipe** (`tools/transcribed/atlas-pipe-dimensions-2012.csv`): DN15 to DN300 from
  Atlas's Carbon Steel Sch 10 column. Atlas publishes no masses, so these 15 are **checked against
  neither a mass nor an area**. What stands in for that check: Atlas's outside diameters and its
  Sch 40, 80 and 120 walls agree with InfraBuild's chart at all 36 sizes the library holds, and its
  Sch 10 walls equal its Sch 10S column (ASME B36.19) at every size from DN15 to DN300. Their
  descriptions carry no mass for the same reason.
- **Stock lengths** are a standard length from Liberty's Table 2: 12 m for UB, UC, PFC, 90 EA and
  up and 150 UA; 9 m for 50 to 75 EA; 6 m for merchant bar. Hollow sections take the length
  Austube's guide packs them in, the shorter where it lists two (66 SHS and RHS sizes come in 8 m
  and 12 m: 8 m). Sizes listed only "by enquiry", the 39 hollow sections the guide doesn't list, and
  schedule pipe have no stock length set: set your supplier's.
- **Grades**: every hot rolled section and merchant bar reads `AS/NZS 3679.1-300`. The hot rolled
  catalogue's Grade Availability page gives 300PLUS (made to exceed AS/NZS 3679.1 grade 300) as the
  standard grade of its structural sections, its notes say 300PLUS replaced grade 250 as the base
  grade, and Table 6 lists 300PLUS as the merchant bar rounds', squares' and flats' structural grade.
- **Pipe names**: the 43 CHS sizes Austube's guide sells as pipe are named by nominal size and AS 1074
  class (`25NB-MED-PIPE`). Each guide mass agrees with the library's published one within 1 %, so the
  sizes are matched (213 of the guide's 215 sizes are in the library; 48.3 x 5.4 and 300 x 200 x 9.0
  are not). The guide has no 20NB, so the 26.9 mm sizes keep their OD names.

## Departures from the sources

- `75x75x5EA`: the table gives a 5.0 mm toe radius on a 4.6 mm leg (a full round toe). SolidCraft
  takes a toe radius of at most the thickness, so it is 4.6 mm here; the area comes out 0.2 %
  above the table's (673.5 for 672 mm²), so this one is checked by mass only.
- `75x75x5EA` is also 0.76 % above its published Ix (0.5673 for 0.563 × 10⁶ mm⁴), from the same
  larger toe.
- `75x50x6UA`: its area, centroid and mass match the table, but its Ix is 0.12 % above the published
  0.468 × 10⁶ mm⁴ (0.4686), just past the rounding: most likely how the mill idealised the root and
  toe in its own calculation. The dimensions are the table's.
- `10SQ`: the table lists 0.790 kg/m, but a 10 mm square bar is 100 mm², 0.785 kg/m at 7850 kg/m³.
  Its mass is not checked.
- `300PFC` and `380PFC` were first entered from a supplier's size list with a 15 mm root radius;
  Liberty's Table 15 gives 14.0 mm, which is used. (The mass alone could not tell them apart.)
