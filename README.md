# SolidCraft weldment profiles

A library of standard steel sections for [SolidCraft](https://github.com/tangency-labs/solidcraft)'s
Frame Member. Pick `150PFC` and you get exactly a 150 PFC: every dimension SolidCraft needs, root
and toe radii included, taken from a cited source and checked.

Each profile is a SolidCraft frame profile file on one of SolidCraft's built-in section kinds, so
SolidCraft builds the exact section and works out its mass and properties from that shape. A
checker in this repository computes each section's properties independently from the same
dimensions and compares its mass and gross area with the figures its source publishes, so a
mistyped dimension shows up before anyone builds a frame from it.

Sizes are Australian (AS/NZS 3679.1 hot rolled sections and merchant bar, AS/NZS 1163 hollow
sections) plus ASME B36.10 schedule pipe. Taper flange beams are left out: they are rarely stocked
now. Other countries' standard sizes may follow.

## What's in the library

Names follow the usual Australian designations: `610UB125`, `310UC158`, `200PFC`,
`100x100x10EA` (named by nominal thickness, built at the actual 9.5 mm), `150x90x8UA`,
`100x100x5.0SHS`, `150x50x3.0RHS`, `88.9x5.0CHS`, `50x6FL`, `20SQ`, `20RB`, `DN50SCH40`.
Open a category to see every section in it.

<!-- library-list:start -->

517 sections in 12 categories. Masses are worked out from each section's dimensions at 7850 kg/m³.

| Category | Sections | Smallest | Largest |
|---|---:|---|---|
| Universal Beam | 28 | `150UB14.0` | `610UB125` |
| Universal Column | 13 | `100UC14.8` | `310UC158` |
| Parallel Flange Channel | 10 | `75PFC` | `380PFC` |
| Equal Angle | 46 | `25x25x3EA` | `200x200x26EA` |
| Unequal Angle | 19 | `65x50x5UA` | `150x100x12UA` |
| Square Hollow Section | 90 | `20x20x1.6SHS` | `400x400x16.0SHS` |
| Rectangular Hollow Section | 89 | `50x20x1.6RHS` | `400x300x16.0RHS` |
| Circular Hollow Section | 73 | `25NB-HVY-PIPE` | `508.0x12.7CHS` |
| Flat Bar | 66 | `20x10FL` | `150x25FL` |
| Square Bar | 6 | `10SQ` | `40SQ` |
| Round Bar | 26 | `10RB` | `90RB` |
| Schedule Pipe | 51 | `DN15SCH10` | `DN300SCH120` |

<details><summary><b>Universal Beam</b> (28)</summary>

| Name | Description | kg/m | Stock length |
|---|---|---:|---|
| `150UB14.0` | 150 UB 14.0, AS/NZS 3679.1-300 | 14.01 | 12 m |
| `150UB18.0` | 150 UB 18.0, AS/NZS 3679.1-300 | 18.02 | 12 m |
| `180UB16.1` | 180 UB 16.1, AS/NZS 3679.1-300 | 16.04 | 12 m |
| `180UB18.1` | 180 UB 18.1, AS/NZS 3679.1-300 | 18.08 | 12 m |
| `180UB22.2` | 180 UB 22.2, AS/NZS 3679.1-300 | 22.15 | 12 m |
| `200UB18.2` | 200 UB 18.2, AS/NZS 3679.1-300 | 18.20 | 12 m |
| `200UB22.3` | 200 UB 22.3, AS/NZS 3679.1-300 | 22.51 | 12 m |
| `200UB25.4` | 200 UB 25.4, AS/NZS 3679.1-300 | 25.36 | 12 m |
| `200UB29.8` | 200 UB 29.8, AS/NZS 3679.1-300 | 30.02 | 12 m |
| `250UB25.7` | 250 UB 25.7, AS/NZS 3679.1-300 | 25.65 | 12 m |
| `250UB31.4` | 250 UB 31.4, AS/NZS 3679.1-300 | 31.47 | 12 m |
| `250UB37.3` | 250 UB 37.3, AS/NZS 3679.1-300 | 37.29 | 12 m |
| `310UB32.0` | 310 UB 32.0, AS/NZS 3679.1-300 | 32.03 | 12 m |
| `310UB40.4` | 310 UB 40.4, AS/NZS 3679.1-300 | 40.88 | 12 m |
| `310UB46.2` | 310 UB 46.2, AS/NZS 3679.1-300 | 46.54 | 12 m |
| `360UB44.7` | 360 UB 44.7, AS/NZS 3679.1-300 | 44.93 | 12 m |
| `360UB50.7` | 360 UB 50.7, AS/NZS 3679.1-300 | 50.81 | 12 m |
| `360UB56.7` | 360 UB 56.7, AS/NZS 3679.1-300 | 56.87 | 12 m |
| `410UB53.7` | 410 UB 53.7, AS/NZS 3679.1-300 | 54.06 | 12 m |
| `410UB59.7` | 410 UB 59.7, AS/NZS 3679.1-300 | 59.96 | 12 m |
| `460UB67.1` | 460 UB 67.1, AS/NZS 3679.1-300 | 67.34 | 12 m |
| `460UB74.6` | 460 UB 74.6, AS/NZS 3679.1-300 | 74.73 | 12 m |
| `460UB82.1` | 460 UB 82.1, AS/NZS 3679.1-300 | 82.15 | 12 m |
| `530UB82.0` | 530 UB 82.0, AS/NZS 3679.1-300 | 82.45 | 12 m |
| `530UB92.4` | 530 UB 92.4, AS/NZS 3679.1-300 | 92.69 | 12 m |
| `610UB101` | 610 UB 101, AS/NZS 3679.1-300 | 101.93 | 12 m |
| `610UB113` | 610 UB 113, AS/NZS 3679.1-300 | 113.57 | 12 m |
| `610UB125` | 610 UB 125, AS/NZS 3679.1-300 | 125.26 | 12 m |

</details>

<details><summary><b>Universal Column</b> (13)</summary>

| Name | Description | kg/m | Stock length |
|---|---|---:|---|
| `100UC14.8` | 100 UC 14.8, AS/NZS 3679.1-300 | 14.81 | 12 m |
| `150UC23.4` | 150 UC 23.4, AS/NZS 3679.1-300 | 23.41 | 12 m |
| `150UC30.0` | 150 UC 30.0, AS/NZS 3679.1-300 | 30.30 | 12 m |
| `150UC37.2` | 150 UC 37.2, AS/NZS 3679.1-300 | 37.16 | 12 m |
| `200UC46.2` | 200 UC 46.2, AS/NZS 3679.1-300 | 46.33 | 12 m |
| `200UC52.2` | 200 UC 52.2, AS/NZS 3679.1-300 | 52.30 | 12 m |
| `200UC59.5` | 200 UC 59.5, AS/NZS 3679.1-300 | 59.82 | 12 m |
| `250UC72.9` | 250 UC 72.9, AS/NZS 3679.1-300 | 73.16 | 12 m |
| `250UC89.5` | 250 UC 89.5, AS/NZS 3679.1-300 | 89.43 | 12 m |
| `310UC96.8` | 310 UC 96.8, AS/NZS 3679.1-300 | 97.12 | 12 m |
| `310UC118` | 310 UC 118, AS/NZS 3679.1-300 | 117.86 | 12 m |
| `310UC137` | 310 UC 137, AS/NZS 3679.1-300 | 137.14 | 12 m |
| `310UC158` | 310 UC 158, AS/NZS 3679.1-300 | 158.07 | 12 m |

</details>

<details><summary><b>Parallel Flange Channel</b> (10)</summary>

| Name | Description | kg/m | Stock length |
|---|---|---:|---|
| `75PFC` | 75 x 40 PFC, AS/NZS 3679.1-300, 5.92 kg/m | 5.92 | 12 m |
| `100PFC` | 100 x 50 PFC, AS/NZS 3679.1-300, 8.33 kg/m | 8.33 | 12 m |
| `125PFC` | 125 x 65 PFC, AS/NZS 3679.1-300, 11.9 kg/m | 11.93 | 12 m |
| `150PFC` | 150 x 75 PFC, AS/NZS 3679.1-300, 17.7 kg/m | 17.69 | 12 m |
| `180PFC` | 180 x 75 PFC, AS/NZS 3679.1-300, 20.9 kg/m | 20.88 | 12 m |
| `200PFC` | 200 x 75 PFC, AS/NZS 3679.1-300, 22.9 kg/m | 22.90 | 12 m |
| `230PFC` | 230 x 75 PFC, AS/NZS 3679.1-300, 25.1 kg/m | 25.13 | 12 m |
| `250PFC` | 250 x 90 PFC, AS/NZS 3679.1-300, 35.5 kg/m | 35.50 | 12 m |
| `300PFC` | 300 x 90 PFC, AS/NZS 3679.1-300, 40.1 kg/m | 40.10 | 12 m |
| `380PFC` | 380 x 100 PFC, AS/NZS 3679.1-300, 55.2 kg/m | 55.22 | 12 m |

</details>

<details><summary><b>Equal Angle</b> (46)</summary>

| Name | Description | kg/m | Stock length |
|---|---|---:|---|
| `25x25x3EA` | 25 x 25 x 3 EA (3.0 mm actual), AS/NZS 3679.1-300, 1.12 kg/m | 1.12 |  |
| `25x25x5EA` | 25 x 25 x 5 EA (4.6 mm actual), AS/NZS 3679.1-300, 1.65 kg/m | 1.65 |  |
| `25x25x6EA` | 25 x 25 x 6 EA (6.0 mm actual), AS/NZS 3679.1-300, 2.08 kg/m | 2.08 |  |
| `30x30x3EA` | 30 x 30 x 3 EA (3.0 mm actual), AS/NZS 3679.1-300, 1.35 kg/m | 1.35 |  |
| `30x30x5EA` | 30 x 30 x 5 EA (4.6 mm actual), AS/NZS 3679.1-300, 2.01 kg/m | 2.01 |  |
| `30x30x6EA` | 30 x 30 x 6 EA (6.0 mm actual), AS/NZS 3679.1-300, 2.56 kg/m | 2.56 |  |
| `40x40x3EA` | 40 x 40 x 3 EA (3.0 mm actual), AS/NZS 3679.1-300, 1.83 kg/m | 1.83 |  |
| `40x40x5EA` | 40 x 40 x 5 EA (4.6 mm actual), AS/NZS 3679.1-300, 2.73 kg/m | 2.73 |  |
| `40x40x6EA` | 40 x 40 x 6 EA (6.0 mm actual), AS/NZS 3679.1-300, 3.50 kg/m | 3.50 |  |
| `45x45x3EA` | 45 x 45 x 3 EA (3.0 mm actual), AS/NZS 3679.1-300, 2.06 kg/m | 2.06 |  |
| `45x45x5EA` | 45 x 45 x 5 EA (4.6 mm actual), AS/NZS 3679.1-300, 3.10 kg/m | 3.10 |  |
| `45x45x6EA` | 45 x 45 x 6 EA (6.0 mm actual), AS/NZS 3679.1-300, 3.97 kg/m | 3.97 |  |
| `50x50x3EA` | 50 x 50 x 3 EA (3.0 mm actual), AS/NZS 3679.1-300, 2.31 kg/m | 2.31 | 9 m |
| `50x50x5EA` | 50 x 50 x 5 EA (4.6 mm actual), AS/NZS 3679.1-300, 3.48 kg/m | 3.48 | 9 m |
| `50x50x6EA` | 50 x 50 x 6 EA (6.0 mm actual), AS/NZS 3679.1-300, 4.46 kg/m | 4.46 | 9 m |
| `50x50x8EA` | 50 x 50 x 8 EA (7.8 mm actual), AS/NZS 3679.1-300, 5.68 kg/m | 5.68 | 9 m |
| `55x55x5EA` | 55 x 55 x 5 EA (4.6 mm actual), AS/NZS 3679.1-300, 3.84 kg/m | 3.84 | 9 m |
| `55x55x6EA` | 55 x 55 x 6 EA (6.0 mm actual), AS/NZS 3679.1-300, 4.93 kg/m | 4.93 | 9 m |
| `65x65x5EA` | 65 x 65 x 5 EA (4.6 mm actual), AS/NZS 3679.1-300, 4.56 kg/m | 4.56 | 9 m |
| `65x65x6EA` | 65 x 65 x 6 EA (6.0 mm actual), AS/NZS 3679.1-300, 5.87 kg/m | 5.87 | 9 m |
| `65x65x8EA` | 65 x 65 x 8 EA (7.8 mm actual), AS/NZS 3679.1-300, 7.51 kg/m | 7.51 | 9 m |
| `65x65x10EA` | 65 x 65 x 10 EA (9.5 mm actual), AS/NZS 3679.1-300, 9.02 kg/m | 9.02 | 9 m |
| `75x75x5EA` | 75 x 75 x 5 EA (4.6 mm actual), AS/NZS 3679.1-300, 5.27 kg/m | 5.29 | 9 m |
| `75x75x6EA` | 75 x 75 x 6 EA (6.0 mm actual), AS/NZS 3679.1-300, 6.81 kg/m | 6.81 | 9 m |
| `75x75x8EA` | 75 x 75 x 8 EA (7.8 mm actual), AS/NZS 3679.1-300, 8.73 kg/m | 8.73 | 9 m |
| `75x75x10EA` | 75 x 75 x 10 EA (9.5 mm actual), AS/NZS 3679.1-300, 10.5 kg/m | 10.50 | 9 m |
| `90x90x6EA` | 90 x 90 x 6 EA (6.0 mm actual), AS/NZS 3679.1-300, 8.22 kg/m | 8.22 | 12 m |
| `90x90x8EA` | 90 x 90 x 8 EA (7.8 mm actual), AS/NZS 3679.1-300, 10.6 kg/m | 10.57 | 12 m |
| `90x90x10EA` | 90 x 90 x 10 EA (9.5 mm actual), AS/NZS 3679.1-300, 12.7 kg/m | 12.74 | 12 m |
| `100x100x6EA` | 100 x 100 x 6 EA (6.0 mm actual), AS/NZS 3679.1-300, 9.16 kg/m | 9.16 | 12 m |
| `100x100x8EA` | 100 x 100 x 8 EA (7.8 mm actual), AS/NZS 3679.1-300, 11.8 kg/m | 11.79 | 12 m |
| `100x100x10EA` | 100 x 100 x 10 EA (9.5 mm actual), AS/NZS 3679.1-300, 14.2 kg/m | 14.23 | 12 m |
| `100x100x12EA` | 100 x 100 x 12 EA (12.0 mm actual), AS/NZS 3679.1-300, 17.7 kg/m | 17.73 | 12 m |
| `125x125x8EA` | 125 x 125 x 8 EA (7.8 mm actual), AS/NZS 3679.1-300, 14.9 kg/m | 14.91 | 12 m |
| `125x125x10EA` | 125 x 125 x 10 EA (9.5 mm actual), AS/NZS 3679.1-300, 18.0 kg/m | 18.02 | 12 m |
| `125x125x12EA` | 125 x 125 x 12 EA (12.0 mm actual), AS/NZS 3679.1-300, 22.5 kg/m | 22.50 | 12 m |
| `125x125x16EA` | 125 x 125 x 16 EA (15.8 mm actual), AS/NZS 3679.1-300, 29.1 kg/m | 29.13 | 12 m |
| `150x150x10EA` | 150 x 150 x 10 EA (9.5 mm actual), AS/NZS 3679.1-300, 21.9 kg/m | 21.86 | 12 m |
| `150x150x12EA` | 150 x 150 x 12 EA (12.0 mm actual), AS/NZS 3679.1-300, 27.3 kg/m | 27.33 | 12 m |
| `150x150x16EA` | 150 x 150 x 16 EA (15.8 mm actual), AS/NZS 3679.1-300, 35.4 kg/m | 35.45 | 12 m |
| `150x150x19EA` | 150 x 150 x 19 EA (19.0 mm actual), AS/NZS 3679.1-300, 42.1 kg/m | 42.11 | 12 m |
| `200x200x13EA` | 200 x 200 x 13 EA (13.0 mm actual), AS/NZS 3679.1-300, 40.0 kg/m | 39.95 | 12 m |
| `200x200x16EA` | 200 x 200 x 16 EA (16.0 mm actual), AS/NZS 3679.1-300, 48.7 kg/m | 48.69 | 12 m |
| `200x200x18EA` | 200 x 200 x 18 EA (18.0 mm actual), AS/NZS 3679.1-300, 54.4 kg/m | 54.44 | 12 m |
| `200x200x20EA` | 200 x 200 x 20 EA (20.0 mm actual), AS/NZS 3679.1-300, 60.1 kg/m | 60.12 | 12 m |
| `200x200x26EA` | 200 x 200 x 26 EA (26.0 mm actual), AS/NZS 3679.1-300, 76.8 kg/m | 76.79 | 12 m |

</details>

<details><summary><b>Unequal Angle</b> (19)</summary>

| Name | Description | kg/m | Stock length |
|---|---|---:|---|
| `65x50x5UA` | 65 x 50 x 5 UA (4.6 mm actual), AS/NZS 3679.1-300, 4.02 kg/m | 4.02 |  |
| `65x50x6UA` | 65 x 50 x 6 UA (6.0 mm actual), AS/NZS 3679.1-300, 5.16 kg/m | 5.16 |  |
| `65x50x8UA` | 65 x 50 x 8 UA (7.8 mm actual), AS/NZS 3679.1-300, 6.59 kg/m | 6.59 |  |
| `75x50x5UA` | 75 x 50 x 5 UA (4.6 mm actual), AS/NZS 3679.1-300, 4.40 kg/m | 4.40 |  |
| `75x50x6UA` | 75 x 50 x 6 UA (6.0 mm actual), AS/NZS 3679.1-300, 5.66 kg/m | 5.66 |  |
| `75x50x8UA` | 75 x 50 x 8 UA (7.8 mm actual), AS/NZS 3679.1-300, 7.23 kg/m | 7.23 |  |
| `100x75x6UA` | 100 x 75 x 6 UA (6.0 mm actual), AS/NZS 3679.1-300, 7.98 kg/m | 7.98 |  |
| `100x75x8UA` | 100 x 75 x 8 UA (7.8 mm actual), AS/NZS 3679.1-300, 10.3 kg/m | 10.26 |  |
| `100x75x10UA` | 100 x 75 x 10 UA (9.5 mm actual), AS/NZS 3679.1-300, 12.4 kg/m | 12.37 |  |
| `125x75x6UA` | 125 x 75 x 6 UA (6.0 mm actual), AS/NZS 3679.1-300, 9.16 kg/m | 9.16 |  |
| `125x75x8UA` | 125 x 75 x 8 UA (7.8 mm actual), AS/NZS 3679.1-300, 11.8 kg/m | 11.79 |  |
| `125x75x10UA` | 125 x 75 x 10 UA (9.5 mm actual), AS/NZS 3679.1-300, 14.2 kg/m | 14.23 |  |
| `125x75x12UA` | 125 x 75 x 12 UA (12.0 mm actual), AS/NZS 3679.1-300, 17.7 kg/m | 17.73 |  |
| `150x90x8UA` | 150 x 90 x 8 UA (7.8 mm actual), AS/NZS 3679.1-300, 14.3 kg/m | 14.30 | 12 m |
| `150x90x10UA` | 150 x 90 x 10 UA (9.5 mm actual), AS/NZS 3679.1-300, 17.3 kg/m | 17.27 | 12 m |
| `150x90x12UA` | 150 x 90 x 12 UA (12.0 mm actual), AS/NZS 3679.1-300, 21.6 kg/m | 21.56 | 12 m |
| `150x90x16UA` | 150 x 90 x 16 UA (15.8 mm actual), AS/NZS 3679.1-300, 27.9 kg/m | 27.89 | 12 m |
| `150x100x10UA` | 150 x 100 x 10 UA (9.5 mm actual), AS/NZS 3679.1-300, 18.0 kg/m | 18.02 | 12 m |
| `150x100x12UA` | 150 x 100 x 12 UA (12.0 mm actual), AS/NZS 3679.1-300, 22.5 kg/m | 22.50 | 12 m |

</details>

<details><summary><b>Square Hollow Section</b> (90)</summary>

| Name | Description | kg/m | Stock length |
|---|---|---:|---|
| `20x20x1.6SHS` | 20 x 20 x 1.6 SHS, AS/NZS 1163 C350L0/C450L0, 0.873 kg/m | 0.87 |  |
| `20x20x2.0SHS` | 20 x 20 x 2.0 SHS, AS/NZS 1163 C350L0/C450L0, 1.05 kg/m | 1.05 |  |
| `25x25x1.6SHS` | 25 x 25 x 1.6 SHS, AS/NZS 1163 C350L0/C450L0, 1.12 kg/m | 1.12 | 6.5 m |
| `25x25x2.0SHS` | 25 x 25 x 2.0 SHS, AS/NZS 1163 C350L0/C450L0, 1.36 kg/m | 1.36 | 6.5 m |
| `25x25x2.5SHS` | 25 x 25 x 2.5 SHS, AS/NZS 1163 C350L0/C450L0, 1.64 kg/m | 1.64 | 6.5 m |
| `25x25x3.0SHS` | 25 x 25 x 3.0 SHS, AS/NZS 1163 C350L0/C450L0, 1.89 kg/m | 1.89 | 6.5 m |
| `30x30x1.6SHS` | 30 x 30 x 1.6 SHS, AS/NZS 1163 C350L0/C450L0, 1.38 kg/m | 1.38 | 8 m |
| `30x30x2.0SHS` | 30 x 30 x 2.0 SHS, AS/NZS 1163 C350L0/C450L0, 1.68 kg/m | 1.68 | 8 m |
| `30x30x2.5SHS` | 30 x 30 x 2.5 SHS, AS/NZS 1163 C350L0/C450L0, 2.03 kg/m | 2.03 | 8 m |
| `30x30x3.0SHS` | 30 x 30 x 3.0 SHS, AS/NZS 1163 C350L0/C450L0, 2.36 kg/m | 2.36 | 8 m |
| `35x35x1.6SHS` | 35 x 35 x 1.6 SHS, AS/NZS 1163 C350L0/C450L0, 1.63 kg/m | 1.63 | 8 m |
| `35x35x2.0SHS` | 35 x 35 x 2.0 SHS, AS/NZS 1163 C350L0/C450L0, 1.99 kg/m | 1.99 | 8 m |
| `35x35x2.5SHS` | 35 x 35 x 2.5 SHS, AS/NZS 1163 C350L0/C450L0, 2.42 kg/m | 2.42 | 8 m |
| `35x35x3.0SHS` | 35 x 35 x 3.0 SHS, AS/NZS 1163 C350L0, 2.83 kg/m | 2.83 | 8 m |
| `40x40x1.6SHS` | 40 x 40 x 1.6 SHS, AS/NZS 1163 C350L0/C450L0, 1.88 kg/m | 1.88 | 8 m |
| `40x40x2.0SHS` | 40 x 40 x 2.0 SHS, AS/NZS 1163 C350L0/C450L0, 2.31 kg/m | 2.31 | 8 m |
| `40x40x2.5SHS` | 40 x 40 x 2.5 SHS, AS/NZS 1163 C350L0/C450L0, 2.82 kg/m | 2.82 | 8 m |
| `40x40x3.0SHS` | 40 x 40 x 3.0 SHS, AS/NZS 1163 C350L0/C450L0, 3.30 kg/m | 3.30 | 8 m |
| `40x40x4.0SHS` | 40 x 40 x 4.0 SHS, AS/NZS 1163 C350L0/C450L0, 4.09 kg/m | 4.09 | 8 m |
| `50x50x1.6SHS` | 50 x 50 x 1.6 SHS, AS/NZS 1163 C350L0/C450L0, 2.38 kg/m | 2.38 | 8 m |
| `50x50x2.0SHS` | 50 x 50 x 2.0 SHS, AS/NZS 1163 C350L0/C450L0, 2.93 kg/m | 2.93 | 8 m |
| `50x50x2.5SHS` | 50 x 50 x 2.5 SHS, AS/NZS 1163 C350L0/C450L0, 3.60 kg/m | 3.60 | 8 m |
| `50x50x3.0SHS` | 50 x 50 x 3.0 SHS, AS/NZS 1163 C350L0, 4.25 kg/m | 4.25 | 8 m |
| `50x50x4.0SHS` | 50 x 50 x 4.0 SHS, AS/NZS 1163 C350L0/C450L0, 5.35 kg/m | 5.35 | 8 m |
| `50x50x5.0SHS` | 50 x 50 x 5.0 SHS, AS/NZS 1163 C350L0/C450L0, 6.39 kg/m | 6.39 | 8 m |
| `50x50x6.0SHS` | 50 x 50 x 6.0 SHS, AS/NZS 1163 C350L0/C450L0, 7.32 kg/m | 7.32 | 8 m |
| `65x65x1.6SHS` | 65 x 65 x 1.6 SHS, AS/NZS 1163 C450L0, 3.13 kg/m | 3.13 | 8 m |
| `65x65x2.0SHS` | 65 x 65 x 2.0 SHS, AS/NZS 1163 C450L0, 3.88 kg/m | 3.88 | 8 m |
| `65x65x2.5SHS` | 65 x 65 x 2.5 SHS, AS/NZS 1163 C450L0, 4.78 kg/m | 4.78 | 8 m |
| `65x65x3.0SHS` | 65 x 65 x 3.0 SHS, AS/NZS 1163 C450L0, 5.66 kg/m | 5.66 | 8 m |
| `65x65x4.0SHS` | 65 x 65 x 4.0 SHS, AS/NZS 1163 C450L0, 7.23 kg/m | 7.23 | 8 m |
| `65x65x5.0SHS` | 65 x 65 x 5.0 SHS, AS/NZS 1163 C450L0, 8.75 kg/m | 8.75 | 8 m |
| `65x65x6.0SHS` | 65 x 65 x 6.0 SHS, AS/NZS 1163 C450L0, 10.1 kg/m | 10.15 | 8 m |
| `75x75x2.0SHS` | 75 x 75 x 2.0 SHS, AS/NZS 1163 C450L0, 4.50 kg/m | 4.50 | 8 m |
| `75x75x2.5SHS` | 75 x 75 x 2.5 SHS, AS/NZS 1163 C450L0, 5.56 kg/m | 5.56 | 8 m |
| `75x75x3.0SHS` | 75 x 75 x 3.0 SHS, AS/NZS 1163 C450L0, 6.60 kg/m | 6.60 | 8 m |
| `75x75x3.5SHS` | 75 x 75 x 3.5 SHS, AS/NZS 1163 C450L0, 7.53 kg/m | 7.53 | 8 m |
| `75x75x4.0SHS` | 75 x 75 x 4.0 SHS, AS/NZS 1163 C450L0, 8.49 kg/m | 8.49 | 8 m |
| `75x75x5.0SHS` | 75 x 75 x 5.0 SHS, AS/NZS 1163 C450L0, 10.3 kg/m | 10.32 | 8 m |
| `75x75x6.0SHS` | 75 x 75 x 6.0 SHS, AS/NZS 1163 C450L0, 12.0 kg/m | 12.03 | 8 m |
| `89x89x2.0SHS` | 89 x 89 x 2.0 SHS, AS/NZS 1163 C450L0, 5.38 kg/m | 5.38 | 8 m |
| `89x89x3.5SHS` | 89 x 89 x 3.5 SHS, AS/NZS 1163 C450L0, 9.07 kg/m | 9.07 | 8 m |
| `89x89x5.0SHS` | 89 x 89 x 5.0 SHS, AS/NZS 1163 C450L0, 12.5 kg/m | 12.51 | 8 m |
| `89x89x6.0SHS` | 89 x 89 x 6.0 SHS, AS/NZS 1163 C450L0, 14.7 kg/m | 14.67 | 8 m |
| `90x90x2.0SHS` | 90 x 90 x 2.0 SHS, AS/NZS 1163 C450L0, 5.45 kg/m | 5.45 |  |
| `90x90x2.5SHS` | 90 x 90 x 2.5 SHS, AS/NZS 1163 C450L0, 6.74 kg/m | 6.74 |  |
| `100x100x2.0SHS` | 100 x 100 x 2.0 SHS, AS/NZS 1163 C450L0, 6.07 kg/m | 6.07 | 8 m |
| `100x100x2.5SHS` | 100 x 100 x 2.5 SHS, AS/NZS 1163 C450L0, 7.53 kg/m | 7.53 | 8 m |
| `100x100x3.0SHS` | 100 x 100 x 3.0 SHS, AS/NZS 1163 C450L0, 8.96 kg/m | 8.96 | 8 m |
| `100x100x4.0SHS` | 100 x 100 x 4.0 SHS, AS/NZS 1163 C450L0, 11.6 kg/m | 11.63 | 8 m |
| `100x100x5.0SHS` | 100 x 100 x 5.0 SHS, AS/NZS 1163 C450L0, 14.2 kg/m | 14.24 | 8 m |
| `100x100x6.0SHS` | 100 x 100 x 6.0 SHS, AS/NZS 1163 C450L0, 16.7 kg/m | 16.74 | 8 m |
| `100x100x8.0SHS` | 100 x 100 x 8.0 SHS, AS/NZS 1163 C450L0, 21.4 kg/m | 21.39 | 12 m |
| `100x100x9.0SHS` | 100 x 100 x 9.0 SHS, AS/NZS 1163 C450L0, 23.5 kg/m | 23.53 | 8 m |
| `100x100x10.0SHS` | 100 x 100 x 10.0 SHS, AS/NZS 1163 C450L0, 25.6 kg/m | 25.56 | 12 m |
| `125x125x4.0SHS` | 125 x 125 x 4.0 SHS, AS/NZS 1163 C450L0, 14.8 kg/m | 14.77 | 8 m |
| `125x125x5.0SHS` | 125 x 125 x 5.0 SHS, AS/NZS 1163 C450L0, 18.2 kg/m | 18.17 | 8 m |
| `125x125x6.0SHS` | 125 x 125 x 6.0 SHS, AS/NZS 1163 C450L0, 21.4 kg/m | 21.45 | 8 m |
| `125x125x8.0SHS` | 125 x 125 x 8.0 SHS, AS/NZS 1163 C450L0, 27.7 kg/m | 27.67 | 12 m |
| `125x125x9.0SHS` | 125 x 125 x 9.0 SHS, AS/NZS 1163 C450L0, 30.6 kg/m | 30.60 | 8 m |
| `125x125x10.0SHS` | 125 x 125 x 10.0 SHS, AS/NZS 1163 C450L0, 33.4 kg/m | 33.41 | 12 m |
| `150x150x5.0SHS` | 150 x 150 x 5.0 SHS, AS/NZS 1163 C450L0, 22.1 kg/m | 22.09 | 8 m |
| `150x150x6.0SHS` | 150 x 150 x 6.0 SHS, AS/NZS 1163 C450L0, 26.2 kg/m | 26.16 | 8 m |
| `150x150x8.0SHS` | 150 x 150 x 8.0 SHS, AS/NZS 1163 C450L0, 33.9 kg/m | 33.95 | 12 m |
| `150x150x9.0SHS` | 150 x 150 x 9.0 SHS, AS/NZS 1163 C450L0, 37.7 kg/m | 37.66 | 8 m |
| `150x150x10.0SHS` | 150 x 150 x 10.0 SHS, AS/NZS 1163 C450L0, 41.3 kg/m | 41.26 | 12 m |
| `200x200x5.0SHS` | 200 x 200 x 5.0 SHS, AS/NZS 1163 C450L0, 29.9 kg/m | 29.94 | 8 m |
| `200x200x6.0SHS` | 200 x 200 x 6.0 SHS, AS/NZS 1163 C450L0, 35.6 kg/m | 35.58 | 8 m |
| `200x200x8.0SHS` | 200 x 200 x 8.0 SHS, AS/NZS 1163 C450L0, 46.5 kg/m | 46.51 | 8 m |
| `200x200x9.0SHS` | 200 x 200 x 9.0 SHS, AS/NZS 1163 C450L0, 51.8 kg/m | 51.79 | 8 m |
| `200x200x10.0SHS` | 200 x 200 x 10.0 SHS, AS/NZS 1163 C450L0, 57.0 kg/m | 56.96 | 12 m |
| `200x200x12.5SHS` | 200 x 200 x 12.5 SHS, AS/NZS 1163 C450L0, 69.4 kg/m | 69.38 | 12 m |
| `200x200x16.0SHS` | 200 x 200 x 16.0 SHS, AS/NZS 1163 C450L0, 85.5 kg/m | 85.54 | 12 m |
| `250x250x6.0SHS` | 250 x 250 x 6.0 SHS, AS/NZS 1163 C450L0, 45.0 kg/m | 45.00 | 8 m |
| `250x250x8.0SHS` | 250 x 250 x 8.0 SHS, AS/NZS 1163 C450L0, 59.1 kg/m | 59.07 | 12 m |
| `250x250x9.0SHS` | 250 x 250 x 9.0 SHS, AS/NZS 1163 C450L0, 65.9 kg/m | 65.92 | 8 m |
| `250x250x10.0SHS` | 250 x 250 x 10.0 SHS, AS/NZS 1163 C450L0, 72.7 kg/m | 72.66 | 12 m |
| `250x250x12.5SHS` | 250 x 250 x 12.5 SHS, AS/NZS 1163 C450L0, 89.0 kg/m | 89.01 | 12 m |
| `250x250x16.0SHS` | 250 x 250 x 16.0 SHS, AS/NZS 1163 C450L0, 111 kg/m | 110.66 | 12 m |
| `300x300x8.0SHS` | 300 x 300 x 8.0 SHS, AS/NZS 1163 C450L0, 71.6 kg/m | 71.63 | 12 m |
| `300x300x10.0SHS` | 300 x 300 x 10.0 SHS, AS/NZS 1163 C450L0, 88.4 kg/m | 88.36 | 12 m |
| `300x300x12.5SHS` | 300 x 300 x 12.5 SHS, AS/NZS 1163 C450L0, 109 kg/m | 108.63 | 12 m |
| `300x300x16.0SHS` | 300 x 300 x 16.0 SHS, AS/NZS 1163 C450L0, 136 kg/m | 135.78 | 12 m |
| `350x350x8.0SHS` | 350 x 350 x 8.0 SHS, AS/NZS 1163 C450L0, 84.2 kg/m | 84.19 | 12 m |
| `350x350x10.0SHS` | 350 x 350 x 10.0 SHS, AS/NZS 1163 C450L0, 104 kg/m | 104.06 | 12 m |
| `350x350x12.5SHS` | 350 x 350 x 12.5 SHS, AS/NZS 1163 C450L0, 128 kg/m | 128.26 | 12 m |
| `350x350x16.0SHS` | 350 x 350 x 16.0 SHS, AS/NZS 1163 C450L0, 161 kg/m | 160.90 | 12 m |
| `400x400x10.0SHS` | 400 x 400 x 10.0 SHS, AS/NZS 1163 C450L0, 120 kg/m | 119.76 | 12 m |
| `400x400x12.5SHS` | 400 x 400 x 12.5 SHS, AS/NZS 1163 C450L0, 148 kg/m | 147.88 | 12 m |
| `400x400x16.0SHS` | 400 x 400 x 16.0 SHS, AS/NZS 1163 C450L0, 186 kg/m | 186.02 | 12 m |

</details>

<details><summary><b>Rectangular Hollow Section</b> (89)</summary>

| Name | Description | kg/m | Stock length |
|---|---|---:|---|
| `50x20x1.6RHS` | 50 x 20 x 1.6 RHS, AS/NZS 1163 C350L0/C450L0, 1.63 kg/m | 1.63 | 8 m |
| `50x20x2.0RHS` | 50 x 20 x 2.0 RHS, AS/NZS 1163 C350L0/C450L0, 1.99 kg/m | 1.99 | 8 m |
| `50x20x2.5RHS` | 50 x 20 x 2.5 RHS, AS/NZS 1163 C350L0/C450L0, 2.42 kg/m | 2.42 | 8 m |
| `50x20x3.0RHS` | 50 x 20 x 3.0 RHS, AS/NZS 1163 C350L0/C450L0, 2.83 kg/m | 2.83 | 8 m |
| `50x25x1.6RHS` | 50 x 25 x 1.6 RHS, AS/NZS 1163 C350L0/C450L0, 1.75 kg/m | 1.75 | 8 m |
| `50x25x2.0RHS` | 50 x 25 x 2.0 RHS, AS/NZS 1163 C350L0/C450L0, 2.15 kg/m | 2.15 | 8 m |
| `50x25x2.5RHS` | 50 x 25 x 2.5 RHS, AS/NZS 1163 C350L0/C450L0, 2.62 kg/m | 2.62 | 8 m |
| `50x25x3.0RHS` | 50 x 25 x 3.0 RHS, AS/NZS 1163 C350L0/C450L0, 3.07 kg/m | 3.07 | 8 m |
| `65x35x2.0RHS` | 65 x 35 x 2.0 RHS, AS/NZS 1163 C350L0/C450L0, 2.93 kg/m | 2.93 | 8 m |
| `65x35x2.5RHS` | 65 x 35 x 2.5 RHS, AS/NZS 1163 C350L0/C450L0, 3.60 kg/m | 3.60 | 8 m |
| `65x35x3.0RHS` | 65 x 35 x 3.0 RHS, AS/NZS 1163 C350L0/C450L0, 4.25 kg/m | 4.25 | 8 m |
| `65x35x4.0RHS` | 65 x 35 x 4.0 RHS, AS/NZS 1163 C350L0/C450L0, 5.35 kg/m | 5.35 | 8 m |
| `75x25x1.6RHS` | 75 x 25 x 1.6 RHS, AS/NZS 1163 C350L0/C450L0, 2.38 kg/m | 2.38 | 8 m |
| `75x25x2.0RHS` | 75 x 25 x 2.0 RHS, AS/NZS 1163 C350L0/C450L0, 2.93 kg/m | 2.93 | 8 m |
| `75x25x2.5RHS` | 75 x 25 x 2.5 RHS, AS/NZS 1163 C350L0/C450L0, 3.60 kg/m | 3.60 | 8 m |
| `75x50x1.6RHS` | 75 x 50 x 1.6 RHS, AS/NZS 1163 C450L0, 3.01 kg/m | 3.01 | 8 m |
| `75x50x2.0RHS` | 75 x 50 x 2.0 RHS, AS/NZS 1163 C450L0, 3.72 kg/m | 3.72 | 8 m |
| `75x50x2.5RHS` | 75 x 50 x 2.5 RHS, AS/NZS 1163 C450L0, 4.58 kg/m | 4.58 | 8 m |
| `75x50x3.0RHS` | 75 x 50 x 3.0 RHS, AS/NZS 1163 C450L0, 5.42 kg/m | 5.42 | 8 m |
| `75x50x4.0RHS` | 75 x 50 x 4.0 RHS, AS/NZS 1163 C450L0, 6.92 kg/m | 6.92 | 8 m |
| `75x50x5.0RHS` | 75 x 50 x 5.0 RHS, AS/NZS 1163 C450L0, 8.35 kg/m | 8.35 | 8 m |
| `75x50x6.0RHS` | 75 x 50 x 6.0 RHS, AS/NZS 1163 C450L0, 9.67 kg/m | 9.67 | 8 m |
| `76x38x2.5RHS` | 76 x 38 x 2.5 RHS, AS/NZS 1163 C450L0, 4.15 kg/m | 4.15 |  |
| `76x38x3.0RHS` | 76 x 38 x 3.0 RHS, AS/NZS 1163 C450L0, 4.90 kg/m | 4.90 |  |
| `76x38x4.0RHS` | 76 x 38 x 4.0 RHS, AS/NZS 1163 C450L0, 6.23 kg/m | 6.23 |  |
| `100x50x1.6RHS` | 100 x 50 x 1.6 RHS, AS/NZS 1163 C450L0, 3.64 kg/m | 3.64 | 8 m |
| `100x50x2.0RHS` | 100 x 50 x 2.0 RHS, AS/NZS 1163 C450L0, 4.50 kg/m | 4.50 | 8 m |
| `100x50x2.5RHS` | 100 x 50 x 2.5 RHS, AS/NZS 1163 C450L0, 5.56 kg/m | 5.56 | 8 m |
| `100x50x3.0RHS` | 100 x 50 x 3.0 RHS, AS/NZS 1163 C450L0, 6.60 kg/m | 6.60 | 8 m |
| `100x50x3.5RHS` | 100 x 50 x 3.5 RHS, AS/NZS 1163 C450L0, 7.53 kg/m | 7.53 | 8 m |
| `100x50x4.0RHS` | 100 x 50 x 4.0 RHS, AS/NZS 1163 C450L0, 8.49 kg/m | 8.49 | 8 m |
| `100x50x5.0RHS` | 100 x 50 x 5.0 RHS, AS/NZS 1163 C450L0, 10.3 kg/m | 10.32 | 8 m |
| `100x50x6.0RHS` | 100 x 50 x 6.0 RHS, AS/NZS 1163 C450L0, 12.0 kg/m | 12.03 | 8 m |
| `102x76x3.5RHS` | 102 x 76 x 3.5 RHS, AS/NZS 1163 C450L0, 9.07 kg/m | 9.07 | 8 m |
| `102x76x5.0RHS` | 102 x 76 x 5.0 RHS, AS/NZS 1163 C450L0, 12.5 kg/m | 12.51 | 8 m |
| `102x76x6.0RHS` | 102 x 76 x 6.0 RHS, AS/NZS 1163 C450L0, 14.7 kg/m | 14.67 | 8 m |
| `125x75x2.0RHS` | 125 x 75 x 2.0 RHS, AS/NZS 1163 C450L0, 6.07 kg/m | 6.07 | 8 m |
| `125x75x2.5RHS` | 125 x 75 x 2.5 RHS, AS/NZS 1163 C450L0, 7.53 kg/m | 7.53 | 8 m |
| `125x75x3.0RHS` | 125 x 75 x 3.0 RHS, AS/NZS 1163 C450L0, 8.96 kg/m | 8.96 | 8 m |
| `125x75x4.0RHS` | 125 x 75 x 4.0 RHS, AS/NZS 1163 C450L0, 11.6 kg/m | 11.63 | 8 m |
| `125x75x5.0RHS` | 125 x 75 x 5.0 RHS, AS/NZS 1163 C450L0, 14.2 kg/m | 14.24 | 8 m |
| `125x75x6.0RHS` | 125 x 75 x 6.0 RHS, AS/NZS 1163 C450L0, 16.7 kg/m | 16.74 | 8 m |
| `127x51x3.5RHS` | 127 x 51 x 3.5 RHS, AS/NZS 1163 C450L0, 9.07 kg/m | 9.07 | 8 m |
| `127x51x5.0RHS` | 127 x 51 x 5.0 RHS, AS/NZS 1163 C450L0, 12.5 kg/m | 12.51 | 8 m |
| `127x51x6.0RHS` | 127 x 51 x 6.0 RHS, AS/NZS 1163 C450L0, 14.7 kg/m | 14.67 | 8 m |
| `150x50x2.0RHS` | 150 x 50 x 2.0 RHS, AS/NZS 1163 C450L0, 6.07 kg/m | 6.07 | 8 m |
| `150x50x2.5RHS` | 150 x 50 x 2.5 RHS, AS/NZS 1163 C450L0, 7.53 kg/m | 7.53 | 8 m |
| `150x50x3.0RHS` | 150 x 50 x 3.0 RHS, AS/NZS 1163 C450L0, 8.96 kg/m | 8.96 | 8 m |
| `150x50x4.0RHS` | 150 x 50 x 4.0 RHS, AS/NZS 1163 C450L0, 11.6 kg/m | 11.63 | 8 m |
| `150x50x5.0RHS` | 150 x 50 x 5.0 RHS, AS/NZS 1163 C450L0, 14.2 kg/m | 14.24 | 8 m |
| `150x50x6.0RHS` | 150 x 50 x 6.0 RHS, AS/NZS 1163 C450L0, 16.7 kg/m | 16.74 | 8 m |
| `150x100x4.0RHS` | 150 x 100 x 4.0 RHS, AS/NZS 1163 C450L0, 14.8 kg/m | 14.77 | 8 m |
| `150x100x5.0RHS` | 150 x 100 x 5.0 RHS, AS/NZS 1163 C450L0, 18.2 kg/m | 18.17 | 8 m |
| `150x100x6.0RHS` | 150 x 100 x 6.0 RHS, AS/NZS 1163 C450L0, 21.4 kg/m | 21.45 | 8 m |
| `150x100x8.0RHS` | 150 x 100 x 8.0 RHS, AS/NZS 1163 C450L0, 27.7 kg/m | 27.67 | 12 m |
| `150x100x9.0RHS` | 150 x 100 x 9.0 RHS, AS/NZS 1163 C450L0, 30.6 kg/m | 30.60 | 8 m |
| `150x100x10.0RHS` | 150 x 100 x 10.0 RHS, AS/NZS 1163 C450L0, 33.4 kg/m | 33.41 |  |
| `152x76x5.0RHS` | 152 x 76 x 5.0 RHS, AS/NZS 1163 C450L0, 16.4 kg/m | 16.44 | 8 m |
| `152x76x6.0RHS` | 152 x 76 x 6.0 RHS, AS/NZS 1163 C450L0, 19.4 kg/m | 19.38 | 8 m |
| `200x100x4.0RHS` | 200 x 100 x 4.0 RHS, AS/NZS 1163 C450L0, 17.9 kg/m | 17.91 | 8 m |
| `200x100x5.0RHS` | 200 x 100 x 5.0 RHS, AS/NZS 1163 C450L0, 22.1 kg/m | 22.09 | 8 m |
| `200x100x6.0RHS` | 200 x 100 x 6.0 RHS, AS/NZS 1163 C450L0, 26.2 kg/m | 26.16 | 8 m |
| `200x100x8.0RHS` | 200 x 100 x 8.0 RHS, AS/NZS 1163 C450L0, 33.9 kg/m | 33.95 | 12 m |
| `200x100x9.0RHS` | 200 x 100 x 9.0 RHS, AS/NZS 1163 C450L0, 37.7 kg/m | 37.66 | 12 m |
| `200x100x10.0RHS` | 200 x 100 x 10.0 RHS, AS/NZS 1163 C450L0, 41.3 kg/m | 41.26 |  |
| `250x150x5.0RHS` | 250 x 150 x 5.0 RHS, AS/NZS 1163 C450L0, 29.9 kg/m | 29.94 | 8 m |
| `250x150x6.0RHS` | 250 x 150 x 6.0 RHS, AS/NZS 1163 C450L0, 35.6 kg/m | 35.58 | 8 m |
| `250x150x8.0RHS` | 250 x 150 x 8.0 RHS, AS/NZS 1163 C450L0, 46.5 kg/m | 46.51 | 8 m |
| `250x150x9.0RHS` | 250 x 150 x 9.0 RHS, AS/NZS 1163 C450L0, 51.8 kg/m | 51.79 | 8 m |
| `250x150x10.0RHS` | 250 x 150 x 10.0 RHS, AS/NZS 1163 C450L0, 57.0 kg/m | 56.96 | 12 m |
| `250x150x12.5RHS` | 250 x 150 x 12.5 RHS, AS/NZS 1163 C450L0, 69.4 kg/m | 69.38 | 12 m |
| `250x150x16.0RHS` | 250 x 150 x 16.0 RHS, AS/NZS 1163 C450L0, 85.5 kg/m | 85.54 | 12 m |
| `300x200x6.0RHS` | 300 x 200 x 6.0 RHS, AS/NZS 1163 C450L0, 45.0 kg/m | 45.00 | 12 m |
| `300x200x8.0RHS` | 300 x 200 x 8.0 RHS, AS/NZS 1163 C450L0, 59.1 kg/m | 59.07 | 8 m |
| `300x200x10.0RHS` | 300 x 200 x 10.0 RHS, AS/NZS 1163 C450L0, 72.7 kg/m | 72.66 | 8 m |
| `300x200x12.5RHS` | 300 x 200 x 12.5 RHS, AS/NZS 1163 C450L0, 89.0 kg/m | 89.01 | 12 m |
| `300x200x16.0RHS` | 300 x 200 x 16.0 RHS, AS/NZS 1163 C450L0, 111 kg/m | 110.66 | 12 m |
| `350x250x8.0RHS` | 350 x 250 x 8.0 RHS, AS/NZS 1163 C450L0, 71.6 kg/m | 71.63 | 12 m |
| `350x250x10.0RHS` | 350 x 250 x 10.0 RHS, AS/NZS 1163 C450L0, 88.4 kg/m | 88.36 | 12 m |
| `350x250x12.5RHS` | 350 x 250 x 12.5 RHS, AS/NZS 1163 C450L0, 109 kg/m | 108.63 | 12 m |
| `350x250x16.0RHS` | 350 x 250 x 16.0 RHS, AS/NZS 1163 C450L0, 136 kg/m | 135.78 | 12 m |
| `400x200x8.0RHS` | 400 x 200 x 8.0 RHS, AS/NZS 1163 C450L0, 71.6 kg/m | 71.63 | 12 m |
| `400x200x10.0RHS` | 400 x 200 x 10.0 RHS, AS/NZS 1163 C450L0, 88.4 kg/m | 88.36 | 12 m |
| `400x200x12.5RHS` | 400 x 200 x 12.5 RHS, AS/NZS 1163 C450L0, 109 kg/m | 108.63 | 12 m |
| `400x200x16.0RHS` | 400 x 200 x 16.0 RHS, AS/NZS 1163 C450L0, 136 kg/m | 135.78 | 12 m |
| `400x300x8.0RHS` | 400 x 300 x 8.0 RHS, AS/NZS 1163 C450L0, 84.2 kg/m | 84.19 | 12 m |
| `400x300x10.0RHS` | 400 x 300 x 10.0 RHS, AS/NZS 1163 C450L0, 104 kg/m | 104.06 | 12 m |
| `400x300x12.5RHS` | 400 x 300 x 12.5 RHS, AS/NZS 1163 C450L0, 128 kg/m | 128.26 | 12 m |
| `400x300x16.0RHS` | 400 x 300 x 16.0 RHS, AS/NZS 1163 C450L0, 161 kg/m | 160.90 | 12 m |

</details>

<details><summary><b>Circular Hollow Section</b> (73)</summary>

| Name | Description | kg/m | Stock length |
|---|---|---:|---|
| `25NB-HVY-PIPE` | 25NB Heavy pipe, 33.7 x 4.0 CHS, AS/NZS 1163 C250L0, 2.93 kg/m | 2.93 | 6.5 m |
| `25NB-LT-PIPE` | 25NB Light pipe, 33.7 x 2.6 CHS, AS/NZS 1163 C350L0, 1.99 kg/m | 1.99 | 6.5 m |
| `25NB-MED-PIPE` | 25NB Medium pipe, 33.7 x 3.2 CHS, AS/NZS 1163 C250L0, 2.41 kg/m | 2.41 | 6.5 m |
| `25NB-XLT-PIPE` | 25NB Extra Light pipe, 33.7 x 2.0 CHS, AS/NZS 1163 C350L0, 1.56 kg/m | 1.56 | 6.5 m |
| `26.9x2.0CHS` | 26.9 x 2.0 CHS, AS/NZS 1163 C350L0, 1.23 kg/m | 1.23 |  |
| `26.9x2.3CHS` | 26.9 x 2.3 CHS, AS/NZS 1163 C350L0, 1.40 kg/m | 1.40 |  |
| `26.9x2.6CHS` | 26.9 x 2.6 CHS, AS/NZS 1163 C250L0, 1.56 kg/m | 1.56 |  |
| `26.9x3.2CHS` | 26.9 x 3.2 CHS, AS/NZS 1163 C250L0, 1.87 kg/m | 1.87 |  |
| `26.9x4.0CHS` | 26.9 x 4.0 CHS, AS/NZS 1163 C250L0, 2.26 kg/m | 2.26 |  |
| `32NB-HVY-PIPE` | 32NB Heavy pipe, 42.4 x 4.0 CHS, AS/NZS 1163 C250L0, 3.79 kg/m | 3.79 | 6.5 m |
| `32NB-LT-PIPE` | 32NB Light pipe, 42.4 x 2.6 CHS, AS/NZS 1163 C350L0, 2.55 kg/m | 2.55 | 6.5 m |
| `32NB-MED-PIPE` | 32NB Medium pipe, 42.4 x 3.2 CHS, AS/NZS 1163 C250L0, 3.09 kg/m | 3.09 | 6.5 m |
| `32NB-XLT-PIPE` | 32NB Extra Light pipe, 42.4 x 2.0 CHS, AS/NZS 1163 C350L0, 1.99 kg/m | 1.99 | 6.5 m |
| `40NB-HVY-PIPE` | 40NB Heavy pipe, 48.3 x 4.0 CHS, AS/NZS 1163 C250L0, 4.37 kg/m | 4.37 | 6.5 m |
| `40NB-LT-PIPE` | 40NB Light pipe, 48.3 x 2.9 CHS, AS/NZS 1163 C350L0, 3.25 kg/m | 3.25 | 6.5 m |
| `40NB-MED-PIPE` | 40NB Medium pipe, 48.3 x 3.2 CHS, AS/NZS 1163 C250L0, 3.56 kg/m | 3.56 | 6.5 m |
| `40NB-XLT-PIPE` | 40NB Extra Light pipe, 48.3 x 2.3 CHS, AS/NZS 1163 C350L0, 2.61 kg/m | 2.61 | 6.5 m |
| `50NB-HVY-PIPE` | 50NB Heavy pipe, 60.3 x 4.5 CHS, AS/NZS 1163 C250L0, 6.19 kg/m | 6.19 | 6.5 m |
| `50NB-LT-PIPE` | 50NB Light pipe, 60.3 x 2.9 CHS, AS/NZS 1163 C350L0, 4.11 kg/m | 4.11 | 6.5 m |
| `50NB-MED-PIPE` | 50NB Medium pipe, 60.3 x 3.6 CHS, AS/NZS 1163 C250L0, 5.03 kg/m | 5.03 | 6.5 m |
| `50NB-XHVY-PIPE` | 50NB Extra Heavy pipe, 60.3 x 5.4 CHS, AS/NZS 1163 C250L0, 7.31 kg/m | 7.31 | 6.5 m |
| `50NB-XLT-PIPE` | 50NB Extra Light pipe, 60.3 x 2.3 CHS, AS/NZS 1163 C350L0, 3.29 kg/m | 3.29 | 6.5 m |
| `65NB-HVY-PIPE` | 65NB Heavy pipe, 76.1 x 4.5 CHS, AS/NZS 1163 C250L0, 7.95 kg/m | 7.95 | 6.5 m |
| `65NB-LT-PIPE` | 65NB Light pipe, 76.1 x 3.2 CHS, AS/NZS 1163 C350L0, 5.75 kg/m | 5.75 | 6.5 m |
| `65NB-MED-PIPE` | 65NB Medium pipe, 76.1 x 3.6 CHS, AS/NZS 1163 C250L0, 6.44 kg/m | 6.44 | 6.5 m |
| `65NB-XHVY-PIPE` | 65NB Extra Heavy pipe, 76.1 x 5.9 CHS, AS/NZS 1163 C250L0, 10.2 kg/m | 10.21 | 6.5 m |
| `65NB-XLT-PIPE` | 65NB Extra Light pipe, 76.1 x 2.3 CHS, AS/NZS 1163 C350L0, 4.19 kg/m | 4.19 | 6.5 m |
| `80NB-HVY-PIPE` | 80NB Heavy pipe, 88.9 x 5.0 CHS, AS/NZS 1163 C250L0, 10.3 kg/m | 10.35 | 6.5 m |
| `80NB-LT-PIPE` | 80NB Light pipe, 88.9 x 3.2 CHS, AS/NZS 1163 C350L0, 6.76 kg/m | 6.76 | 6.5 m |
| `80NB-MED-PIPE` | 80NB Medium pipe, 88.9 x 4.0 CHS, AS/NZS 1163 C250L0, 8.38 kg/m | 8.38 | 6.5 m |
| `80NB-XHVY-PIPE` | 80NB Extra Heavy pipe, 88.9 x 5.9 CHS, AS/NZS 1163 C250L0, 12.1 kg/m | 12.08 | 6.5 m |
| `80NB-XLT-PIPE` | 80NB Extra Light pipe, 88.9 x 2.6 CHS, AS/NZS 1163 C350L0, 5.53 kg/m | 5.53 | 6.5 m |
| `90NB-HVY-PIPE` | 90NB Heavy pipe, 101.6 x 5.0 CHS, AS/NZS 1163 C250L0, 11.9 kg/m | 11.91 | 6.5 m |
| `90NB-LT-PIPE` | 90NB Light pipe, 101.6 x 3.2 CHS, AS/NZS 1163 C350L0, 7.77 kg/m | 7.77 | 6.5 m |
| `90NB-MED-PIPE` | 90NB Medium pipe, 101.6 x 4.0 CHS, AS/NZS 1163 C250L0, 9.63 kg/m | 9.63 | 6.5 m |
| `90NB-XLT-PIPE` | 90NB Extra Light pipe, 101.6 x 2.6 CHS, AS/NZS 1163 C350L0, 6.35 kg/m | 6.35 | 6.5 m |
| `100NB-HVY-PIPE` | 100NB Heavy pipe, 114.3 x 5.4 CHS, AS/NZS 1163 C250L0, 14.5 kg/m | 14.50 | 6.5 m |
| `100NB-LT-PIPE` | 100NB Light pipe, 114.3 x 3.6 CHS, AS/NZS 1163 C350L0, 9.83 kg/m | 9.83 | 6.5 m |
| `100NB-MED-PIPE` | 100NB Medium pipe, 114.3 x 4.5 CHS, AS/NZS 1163 C250L0, 12.2 kg/m | 12.19 | 6.5 m |
| `100NB-XLT-PIPE` | 100NB Extra Light pipe, 114.3 x 3.2 CHS, AS/NZS 1163 C350L0, 8.77 kg/m | 8.77 | 6.5 m |
| `125NB-HVY-PIPE` | 125NB Heavy pipe, 139.7 x 5.4 CHS, AS/NZS 1163 C250L0, 17.9 kg/m | 17.89 | 6.5 m |
| `125NB-LT-PIPE` | 125NB Light pipe, 139.7 x 3.5 CHS, AS/NZS 1163 C350L0, 11.8 kg/m | 11.76 | 6.5 m |
| `125NB-MED-PIPE` | 125NB Medium pipe, 139.7 x 5.0 CHS, AS/NZS 1163 C250L0, 16.6 kg/m | 16.61 | 6.5 m |
| `125NB-XLT-PIPE` | 125NB Extra Light pipe, 139.7 x 3.0 CHS, AS/NZS 1163 C350L0, 10.1 kg/m | 10.11 | 6.5 m |
| `150NB-HVY-PIPE` | 150NB Heavy pipe, 165.1 x 5.4 CHS, AS/NZS 1163 C250L0, 21.3 kg/m | 21.27 | 6.5 m |
| `150NB-LT-PIPE` | 150NB Light pipe, 165.1 x 3.5 CHS, AS/NZS 1163 C350L0, 13.9 kg/m | 13.95 | 6.5 m |
| `150NB-MED-PIPE` | 150NB Medium pipe, 165.1 x 5.0 CHS, AS/NZS 1163 C250L0, 19.7 kg/m | 19.74 | 6.5 m |
| `150NB-XLT-PIPE` | 150NB Extra Light pipe, 165.1 x 3.0 CHS, AS/NZS 1163 C350L0, 12.0 kg/m | 11.99 | 6.5 m |
| `168.3x4.8CHS` | 168.3 x 4.8 CHS, AS/NZS 1163 C350L0, 19.4 kg/m | 19.35 |  |
| `168.3x6.4CHS` | 168.3 x 6.4 CHS, AS/NZS 1163 C350L0, 25.6 kg/m | 25.55 |  |
| `168.3x7.1CHS` | 168.3 x 7.1 CHS, AS/NZS 1163 C350L0, 28.2 kg/m | 28.23 |  |
| `219.1x4.8CHS` | 219.1 x 4.8 CHS, AS/NZS 1163 C350L0, 25.4 kg/m | 25.37 |  |
| `219.1x6.4CHS` | 219.1 x 6.4 CHS, AS/NZS 1163 C350L0, 33.6 kg/m | 33.57 |  |
| `219.1x8.2CHS` | 219.1 x 8.2 CHS, AS/NZS 1163 C350L0, 42.6 kg/m | 42.65 |  |
| `273.1x4.8CHS` | 273.1 x 4.8 CHS, AS/NZS 1163 C350L0, 31.8 kg/m | 31.76 |  |
| `273.1x6.4CHS` | 273.1 x 6.4 CHS, AS/NZS 1163 C350L0, 42.1 kg/m | 42.09 |  |
| `273.1x9.3CHS` | 273.1 x 9.3 CHS, AS/NZS 1163 C350L0, 60.5 kg/m | 60.50 |  |
| `273.1x12.7CHS` | 273.1 x 12.7 CHS, AS/NZS 1163 C350L0, 81.6 kg/m | 81.56 |  |
| `323.9x6.4CHS` | 323.9 x 6.4 CHS, AS/NZS 1163 C350L0, 50.1 kg/m | 50.11 |  |
| `323.9x9.5CHS` | 323.9 x 9.5 CHS, AS/NZS 1163 C350L0, 73.7 kg/m | 73.66 |  |
| `323.9x12.7CHS` | 323.9 x 12.7 CHS, AS/NZS 1163 C350L0, 97.5 kg/m | 97.47 |  |
| `355.6x6.4CHS` | 355.6 x 6.4 CHS, AS/NZS 1163 C350L0, 55.1 kg/m | 55.12 |  |
| `355.6x9.5CHS` | 355.6 x 9.5 CHS, AS/NZS 1163 C350L0, 81.1 kg/m | 81.09 |  |
| `355.6x12.7CHS` | 355.6 x 12.7 CHS, AS/NZS 1163 C350L0, 107 kg/m | 107.40 |  |
| `406.4x6.4CHS` | 406.4 x 6.4 CHS, AS/NZS 1163 C350L0, 63.1 kg/m | 63.13 |  |
| `406.4x9.5CHS` | 406.4 x 9.5 CHS, AS/NZS 1163 C350L0, 93.0 kg/m | 92.99 |  |
| `406.4x12.7CHS` | 406.4 x 12.7 CHS, AS/NZS 1163 C350L0, 123 kg/m | 123.31 |  |
| `457.0x6.4CHS` | 457.0 x 6.4 CHS, AS/NZS 1163 C350L0, 71.1 kg/m | 71.12 |  |
| `457.0x9.5CHS` | 457.0 x 9.5 CHS, AS/NZS 1163 C350L0, 105 kg/m | 104.84 |  |
| `457.0x12.7CHS` | 457.0 x 12.7 CHS, AS/NZS 1163 C350L0, 139 kg/m | 139.16 |  |
| `508.0x6.4CHS` | 508.0 x 6.4 CHS, AS/NZS 1163 C350L0, 79.2 kg/m | 79.17 |  |
| `508.0x9.5CHS` | 508.0 x 9.5 CHS, AS/NZS 1163 C350L0, 117 kg/m | 116.79 |  |
| `508.0x12.7CHS` | 508.0 x 12.7 CHS, AS/NZS 1163 C350L0, 155 kg/m | 155.13 |  |

</details>

<details><summary><b>Flat Bar</b> (66)</summary>

| Name | Description | kg/m | Stock length |
|---|---|---:|---|
| `20x10FL` | 20 x 10 flat bar, AS/NZS 3679.1-300, 1.57 kg/m | 1.57 | 6 m |
| `25x5FL` | 25 x 5 flat bar, AS/NZS 3679.1-300, 0.981 kg/m | 0.98 | 6 m |
| `25x6FL` | 25 x 6 flat bar, AS/NZS 3679.1-300, 1.18 kg/m | 1.18 | 6 m |
| `25x8FL` | 25 x 8 flat bar, AS/NZS 3679.1-300, 1.57 kg/m | 1.57 | 6 m |
| `25x10FL` | 25 x 10 flat bar, AS/NZS 3679.1-300, 1.96 kg/m | 1.96 | 6 m |
| `25x12FL` | 25 x 12 flat bar, AS/NZS 3679.1-300, 2.36 kg/m | 2.36 | 6 m |
| `32x5FL` | 32 x 5 flat bar, AS/NZS 3679.1-300, 1.26 kg/m | 1.26 | 6 m |
| `32x6FL` | 32 x 6 flat bar, AS/NZS 3679.1-300, 1.51 kg/m | 1.51 | 6 m |
| `32x8FL` | 32 x 8 flat bar, AS/NZS 3679.1-300, 2.01 kg/m | 2.01 | 6 m |
| `32x10FL` | 32 x 10 flat bar, AS/NZS 3679.1-300, 2.51 kg/m | 2.51 | 6 m |
| `32x12FL` | 32 x 12 flat bar, AS/NZS 3679.1-300, 3.01 kg/m | 3.01 | 6 m |
| `40x5FL` | 40 x 5 flat bar, AS/NZS 3679.1-300, 1.57 kg/m | 1.57 | 6 m |
| `40x6FL` | 40 x 6 flat bar, AS/NZS 3679.1-300, 1.88 kg/m | 1.88 | 6 m |
| `40x8FL` | 40 x 8 flat bar, AS/NZS 3679.1-300, 2.51 kg/m | 2.51 | 6 m |
| `40x10FL` | 40 x 10 flat bar, AS/NZS 3679.1-300, 3.14 kg/m | 3.14 | 6 m |
| `40x12FL` | 40 x 12 flat bar, AS/NZS 3679.1-300, 3.77 kg/m | 3.77 | 6 m |
| `40x16FL` | 40 x 16 flat bar, AS/NZS 3679.1-300, 5.02 kg/m | 5.02 | 6 m |
| `40x20FL` | 40 x 20 flat bar, AS/NZS 3679.1-300, 6.28 kg/m | 6.28 | 6 m |
| `50x5FL` | 50 x 5 flat bar, AS/NZS 3679.1-300, 1.96 kg/m | 1.96 | 6 m |
| `50x6FL` | 50 x 6 flat bar, AS/NZS 3679.1-300, 2.36 kg/m | 2.36 | 6 m |
| `50x8FL` | 50 x 8 flat bar, AS/NZS 3679.1-300, 3.14 kg/m | 3.14 | 6 m |
| `50x10FL` | 50 x 10 flat bar, AS/NZS 3679.1-300, 3.93 kg/m | 3.93 | 6 m |
| `50x12FL` | 50 x 12 flat bar, AS/NZS 3679.1-300, 4.71 kg/m | 4.71 | 6 m |
| `50x16FL` | 50 x 16 flat bar, AS/NZS 3679.1-300, 6.28 kg/m | 6.28 | 6 m |
| `50x20FL` | 50 x 20 flat bar, AS/NZS 3679.1-300, 7.85 kg/m | 7.85 | 6 m |
| `50x25FL` | 50 x 25 flat bar, AS/NZS 3679.1-300, 9.81 kg/m | 9.81 | 6 m |
| `65x5FL` | 65 x 5 flat bar, AS/NZS 3679.1-300, 2.55 kg/m | 2.55 | 6 m |
| `65x6FL` | 65 x 6 flat bar, AS/NZS 3679.1-300, 3.06 kg/m | 3.06 | 6 m |
| `65x8FL` | 65 x 8 flat bar, AS/NZS 3679.1-300, 4.08 kg/m | 4.08 | 6 m |
| `65x10FL` | 65 x 10 flat bar, AS/NZS 3679.1-300, 5.10 kg/m | 5.10 | 6 m |
| `65x12FL` | 65 x 12 flat bar, AS/NZS 3679.1-300, 6.12 kg/m | 6.12 | 6 m |
| `65x16FL` | 65 x 16 flat bar, AS/NZS 3679.1-300, 8.16 kg/m | 8.16 | 6 m |
| `65x20FL` | 65 x 20 flat bar, AS/NZS 3679.1-300, 10.2 kg/m | 10.20 | 6 m |
| `75x5FL` | 75 x 5 flat bar, AS/NZS 3679.1-300, 2.94 kg/m | 2.94 | 6 m |
| `75x6FL` | 75 x 6 flat bar, AS/NZS 3679.1-300, 3.53 kg/m | 3.53 | 6 m |
| `75x8FL` | 75 x 8 flat bar, AS/NZS 3679.1-300, 4.71 kg/m | 4.71 | 6 m |
| `75x10FL` | 75 x 10 flat bar, AS/NZS 3679.1-300, 5.89 kg/m | 5.89 | 6 m |
| `75x12FL` | 75 x 12 flat bar, AS/NZS 3679.1-300, 7.07 kg/m | 7.07 | 6 m |
| `75x16FL` | 75 x 16 flat bar, AS/NZS 3679.1-300, 9.42 kg/m | 9.42 | 6 m |
| `75x20FL` | 75 x 20 flat bar, AS/NZS 3679.1-300, 11.8 kg/m | 11.78 | 6 m |
| `75x25FL` | 75 x 25 flat bar, AS/NZS 3679.1-300, 14.7 kg/m | 14.72 | 6 m |
| `90x6FL` | 90 x 6 flat bar, AS/NZS 3679.1-300, 4.24 kg/m | 4.24 | 6 m |
| `90x8FL` | 90 x 8 flat bar, AS/NZS 3679.1-300, 5.65 kg/m | 5.65 | 6 m |
| `90x10FL` | 90 x 10 flat bar, AS/NZS 3679.1-300, 7.07 kg/m | 7.07 | 6 m |
| `90x12FL` | 90 x 12 flat bar, AS/NZS 3679.1-300, 8.48 kg/m | 8.48 | 6 m |
| `100x5FL` | 100 x 5 flat bar, AS/NZS 3679.1-300, 3.93 kg/m | 3.93 | 6 m |
| `100x6FL` | 100 x 6 flat bar, AS/NZS 3679.1-300, 4.71 kg/m | 4.71 | 6 m |
| `100x8FL` | 100 x 8 flat bar, AS/NZS 3679.1-300, 6.28 kg/m | 6.28 | 6 m |
| `100x10FL` | 100 x 10 flat bar, AS/NZS 3679.1-300, 7.85 kg/m | 7.85 | 6 m |
| `100x12FL` | 100 x 12 flat bar, AS/NZS 3679.1-300, 9.42 kg/m | 9.42 | 6 m |
| `100x16FL` | 100 x 16 flat bar, AS/NZS 3679.1-300, 12.6 kg/m | 12.56 | 6 m |
| `100x20FL` | 100 x 20 flat bar, AS/NZS 3679.1-300, 15.7 kg/m | 15.70 | 6 m |
| `100x25FL` | 100 x 25 flat bar, AS/NZS 3679.1-300, 19.6 kg/m | 19.63 | 6 m |
| `110x10FL` | 110 x 10 flat bar, AS/NZS 3679.1-300, 8.64 kg/m | 8.64 | 6 m |
| `130x8FL` | 130 x 8 flat bar, AS/NZS 3679.1-300, 8.16 kg/m | 8.16 | 6 m |
| `130x10FL` | 130 x 10 flat bar, AS/NZS 3679.1-300, 10.2 kg/m | 10.20 | 6 m |
| `130x12FL` | 130 x 12 flat bar, AS/NZS 3679.1-300, 12.2 kg/m | 12.25 | 6 m |
| `130x16FL` | 130 x 16 flat bar, AS/NZS 3679.1-300, 16.3 kg/m | 16.33 | 6 m |
| `130x20FL` | 130 x 20 flat bar, AS/NZS 3679.1-300, 20.4 kg/m | 20.41 | 6 m |
| `130x25FL` | 130 x 25 flat bar, AS/NZS 3679.1-300, 25.5 kg/m | 25.51 | 6 m |
| `150x8FL` | 150 x 8 flat bar, AS/NZS 3679.1-300, 9.42 kg/m | 9.42 | 6 m |
| `150x10FL` | 150 x 10 flat bar, AS/NZS 3679.1-300, 11.8 kg/m | 11.78 | 6 m |
| `150x12FL` | 150 x 12 flat bar, AS/NZS 3679.1-300, 14.1 kg/m | 14.13 | 6 m |
| `150x16FL` | 150 x 16 flat bar, AS/NZS 3679.1-300, 18.8 kg/m | 18.84 | 6 m |
| `150x20FL` | 150 x 20 flat bar, AS/NZS 3679.1-300, 23.6 kg/m | 23.55 | 6 m |
| `150x25FL` | 150 x 25 flat bar, AS/NZS 3679.1-300, 29.4 kg/m | 29.44 | 6 m |

</details>

<details><summary><b>Square Bar</b> (6)</summary>

| Name | Description | kg/m | Stock length |
|---|---|---:|---|
| `10SQ` | 10 square bar, AS/NZS 3679.1-300 | 0.78 | 6 m |
| `12SQ` | 12 square bar, AS/NZS 3679.1-300, 1.13 kg/m | 1.13 | 6 m |
| `16SQ` | 16 square bar, AS/NZS 3679.1-300, 2.01 kg/m | 2.01 | 6 m |
| `20SQ` | 20 square bar, AS/NZS 3679.1-300, 3.14 kg/m | 3.14 | 6 m |
| `25SQ` | 25 square bar, AS/NZS 3679.1-300, 4.91 kg/m | 4.91 | 6 m |
| `40SQ` | 40 square bar, AS/NZS 3679.1-300, 12.5 kg/m | 12.56 | 6 m |

</details>

<details><summary><b>Round Bar</b> (26)</summary>

| Name | Description | kg/m | Stock length |
|---|---|---:|---|
| `10RB` | 10 round bar, AS/NZS 3679.1-300, 0.616 kg/m | 0.62 | 6 m |
| `12RB` | 12 round bar, AS/NZS 3679.1-300, 0.887 kg/m | 0.89 | 6 m |
| `13RB` | 13 round bar, AS/NZS 3679.1-300, 1.04 kg/m | 1.04 | 6 m |
| `14RB` | 14 round bar, AS/NZS 3679.1-300, 1.21 kg/m | 1.21 | 6 m |
| `15RB` | 15 round bar, AS/NZS 3679.1-300, 1.39 kg/m | 1.39 | 6 m |
| `16RB` | 16 round bar, AS/NZS 3679.1-300, 1.58 kg/m | 1.58 | 6 m |
| `17RB` | 17 round bar, AS/NZS 3679.1-300, 1.78 kg/m | 1.78 | 6 m |
| `18RB` | 18 round bar, AS/NZS 3679.1-300, 1.99 kg/m | 2.00 | 6 m |
| `19RB` | 19 round bar, AS/NZS 3679.1-300, 2.23 kg/m | 2.23 | 6 m |
| `20RB` | 20 round bar, AS/NZS 3679.1-300, 2.46 kg/m | 2.47 | 6 m |
| `22RB` | 22 round bar, AS/NZS 3679.1-300, 2.98 kg/m | 2.98 | 6 m |
| `24RB` | 24 round bar, AS/NZS 3679.1-300, 3.55 kg/m | 3.55 | 6 m |
| `27RB` | 27 round bar, AS/NZS 3679.1-300, 4.49 kg/m | 4.49 | 6 m |
| `30RB` | 30 round bar, AS/NZS 3679.1-300, 5.55 kg/m | 5.55 | 6 m |
| `33RB` | 33 round bar, AS/NZS 3679.1-300, 6.71 kg/m | 6.71 | 6 m |
| `36RB` | 36 round bar, AS/NZS 3679.1-300, 7.99 kg/m | 7.99 | 6 m |
| `39RB` | 39 round bar, AS/NZS 3679.1-300, 9.38 kg/m | 9.38 | 6 m |
| `42RB` | 42 round bar, AS/NZS 3679.1-300, 10.9 kg/m | 10.88 | 6 m |
| `45RB` | 45 round bar, AS/NZS 3679.1-300, 12.5 kg/m | 12.48 | 6 m |
| `48RB` | 48 round bar, AS/NZS 3679.1-300, 14.2 kg/m | 14.21 | 6 m |
| `50RB` | 50 round bar, AS/NZS 3679.1-300, 15.4 kg/m | 15.41 | 6 m |
| `56RB` | 56 round bar, AS/NZS 3679.1-300, 19.3 kg/m | 19.33 | 6 m |
| `60RB` | 60 round bar, AS/NZS 3679.1-300, 22.2 kg/m | 22.20 | 6 m |
| `65RB` | 65 round bar, AS/NZS 3679.1-300, 26.0 kg/m | 26.05 | 6 m |
| `75RB` | 75 round bar, AS/NZS 3679.1-300, 34.7 kg/m | 34.68 | 6 m |
| `90RB` | 90 round bar, AS/NZS 3679.1-300, 49.9 kg/m | 49.94 | 6 m |

</details>

<details><summary><b>Schedule Pipe</b> (51)</summary>

| Name | Description | kg/m | Stock length |
|---|---|---:|---|
| `DN15SCH10` | DN15 (NPS 1/2) Schedule 10 pipe, ASME B36.10, 21.3 x 2.11 | 1.00 |  |
| `DN15SCH40` | DN15 (NPS 1/2) Schedule 40 pipe, ASME B36.10, 21.3 x 2.77, 1.27 kg/m | 1.27 |  |
| `DN15SCH80` | DN15 (NPS 1/2) Schedule 80 pipe, ASME B36.10, 21.3 x 3.73, 1.62 kg/m | 1.62 |  |
| `DN20SCH10` | DN20 (NPS 3/4) Schedule 10 pipe, ASME B36.10, 26.7 x 2.11 | 1.28 |  |
| `DN20SCH40` | DN20 (NPS 3/4) Schedule 40 pipe, ASME B36.10, 26.7 x 2.87, 1.69 kg/m | 1.69 |  |
| `DN20SCH80` | DN20 (NPS 3/4) Schedule 80 pipe, ASME B36.10, 26.7 x 3.91, 2.20 kg/m | 2.20 |  |
| `DN25SCH10` | DN25 (NPS 1) Schedule 10 pipe, ASME B36.10, 33.4 x 2.77 | 2.09 |  |
| `DN25SCH40` | DN25 (NPS 1) Schedule 40 pipe, ASME B36.10, 33.4 x 3.38, 2.50 kg/m | 2.50 |  |
| `DN25SCH80` | DN25 (NPS 1) Schedule 80 pipe, ASME B36.10, 33.4 x 4.55, 3.24 kg/m | 3.24 |  |
| `DN32SCH10` | DN32 (NPS 1-1/4) Schedule 10 pipe, ASME B36.10, 42.2 x 2.77 | 2.69 |  |
| `DN32SCH40` | DN32 (NPS 1-1/4) Schedule 40 pipe, ASME B36.10, 42.2 x 3.56, 3.39 kg/m | 3.39 |  |
| `DN32SCH80` | DN32 (NPS 1-1/4) Schedule 80 pipe, ASME B36.10, 42.2 x 4.85, 4.47 kg/m | 4.47 |  |
| `DN40SCH10` | DN40 (NPS 1-1/2) Schedule 10 pipe, ASME B36.10, 48.3 x 2.77 | 3.11 |  |
| `DN40SCH40` | DN40 (NPS 1-1/2) Schedule 40 pipe, ASME B36.10, 48.3 x 3.68, 4.05 kg/m | 4.05 |  |
| `DN40SCH80` | DN40 (NPS 1-1/2) Schedule 80 pipe, ASME B36.10, 48.3 x 5.08, 5.41 kg/m | 5.41 |  |
| `DN50SCH10` | DN50 (NPS 2) Schedule 10 pipe, ASME B36.10, 60.3 x 2.77 | 3.93 |  |
| `DN50SCH40` | DN50 (NPS 2) Schedule 40 pipe, ASME B36.10, 60.3 x 3.91, 5.44 kg/m | 5.44 |  |
| `DN50SCH80` | DN50 (NPS 2) Schedule 80 pipe, ASME B36.10, 60.3 x 5.54, 7.48 kg/m | 7.48 |  |
| `DN65SCH10` | DN65 (NPS 2-1/2) Schedule 10 pipe, ASME B36.10, 73.0 x 3.05 | 5.26 |  |
| `DN65SCH40` | DN65 (NPS 2-1/2) Schedule 40 pipe, ASME B36.10, 73.0 x 5.16, 8.63 kg/m | 8.63 |  |
| `DN65SCH80` | DN65 (NPS 2-1/2) Schedule 80 pipe, ASME B36.10, 73.0 x 7.01, 11.41 kg/m | 11.41 |  |
| `DN80SCH10` | DN80 (NPS 3) Schedule 10 pipe, ASME B36.10, 88.9 x 3.05 | 6.46 |  |
| `DN80SCH40` | DN80 (NPS 3) Schedule 40 pipe, ASME B36.10, 88.9 x 5.49, 11.29 kg/m | 11.29 |  |
| `DN80SCH80` | DN80 (NPS 3) Schedule 80 pipe, ASME B36.10, 88.9 x 7.62, 15.27 kg/m | 15.27 |  |
| `DN90SCH10` | DN90 (NPS 3-1/2) Schedule 10 pipe, ASME B36.10, 101.6 x 3.05 | 7.41 |  |
| `DN90SCH40` | DN90 (NPS 3-1/2) Schedule 40 pipe, ASME B36.10, 101.6 x 5.74, 13.57 kg/m | 13.57 |  |
| `DN90SCH80` | DN90 (NPS 3-1/2) Schedule 80 pipe, ASME B36.10, 101.6 x 8.08, 18.63 kg/m | 18.64 |  |
| `DN100SCH10` | DN100 (NPS 4) Schedule 10 pipe, ASME B36.10, 114.3 x 3.05 | 8.37 |  |
| `DN100SCH40` | DN100 (NPS 4) Schedule 40 pipe, ASME B36.10, 114.3 x 6.02, 16.07 kg/m | 16.08 |  |
| `DN100SCH80` | DN100 (NPS 4) Schedule 80 pipe, ASME B36.10, 114.3 x 8.56, 22.32 kg/m | 22.32 |  |
| `DN100SCH120` | DN100 (NPS 4) Schedule 120 pipe, ASME B36.10, 114.3 x 11.13, 28.32 kg/m | 28.32 |  |
| `DN125SCH10` | DN125 (NPS 5) Schedule 10 pipe, ASME B36.10, 141.3 x 3.40 | 11.56 |  |
| `DN125SCH40` | DN125 (NPS 5) Schedule 40 pipe, ASME B36.10, 141.3 x 6.55, 21.77 kg/m | 21.77 |  |
| `DN125SCH80` | DN125 (NPS 5) Schedule 80 pipe, ASME B36.10, 141.3 x 9.53, 30.97 kg/m | 30.97 |  |
| `DN125SCH120` | DN125 (NPS 5) Schedule 120 pipe, ASME B36.10, 141.3 x 12.7, 40.28 kg/m | 40.28 |  |
| `DN150SCH10` | DN150 (NPS 6) Schedule 10 pipe, ASME B36.10, 168.3 x 3.40 | 13.83 |  |
| `DN150SCH40` | DN150 (NPS 6) Schedule 40 pipe, ASME B36.10, 168.3 x 7.11, 28.26 kg/m | 28.26 |  |
| `DN150SCH80` | DN150 (NPS 6) Schedule 80 pipe, ASME B36.10, 168.3 x 10.97, 42.56 kg/m | 42.56 |  |
| `DN150SCH120` | DN150 (NPS 6) Schedule 120 pipe, ASME B36.10, 168.3 x 14.27, 54.20 kg/m | 54.21 |  |
| `DN200SCH10` | DN200 (NPS 8) Schedule 10 pipe, ASME B36.10, 219.1 x 3.76 | 19.97 |  |
| `DN200SCH40` | DN200 (NPS 8) Schedule 40 pipe, ASME B36.10, 219.1 x 8.18, 42.55 kg/m | 42.55 |  |
| `DN200SCH80` | DN200 (NPS 8) Schedule 80 pipe, ASME B36.10, 219.1 x 12.7, 64.64 kg/m | 64.64 |  |
| `DN200SCH120` | DN200 (NPS 8) Schedule 120 pipe, ASME B36.10, 219.1 x 18.26, 90.44 kg/m | 90.44 |  |
| `DN250SCH10` | DN250 (NPS 10) Schedule 10 pipe, ASME B36.10, 273.1 x 4.19 | 27.79 |  |
| `DN250SCH40` | DN250 (NPS 10) Schedule 40 pipe, ASME B36.10, 273.1 x 9.27, 60.31 kg/m | 60.31 |  |
| `DN250SCH80` | DN250 (NPS 10) Schedule 80 pipe, ASME B36.10, 273.1 x 15.09, 96.01 kg/m | 96.02 |  |
| `DN250SCH120` | DN250 (NPS 10) Schedule 120 pipe, ASME B36.10, 273.1 x 21.44, 133.06 kg/m | 133.06 |  |
| `DN300SCH10` | DN300 (NPS 12) Schedule 10 pipe, ASME B36.10, 323.9 x 4.57 | 35.99 |  |
| `DN300SCH40` | DN300 (NPS 12) Schedule 40 pipe, ASME B36.10, 323.9 x 10.31, 79.73 kg/m | 79.73 |  |
| `DN300SCH80` | DN300 (NPS 12) Schedule 80 pipe, ASME B36.10, 323.9 x 17.48, 132.08 kg/m | 132.09 |  |
| `DN300SCH120` | DN300 (NPS 12) Schedule 120 pipe, ASME B36.10, 323.9 x 25.4, 186.97 kg/m | 186.98 |  |

</details>

<!-- library-list:end -->

## Using it in SolidCraft

Personal profile folders are part of SolidCraft's profile library work (frame profiles with
categories and placement points). Until that is in a SolidCraft release, use a build that has it.

1. Clone or download this repository.
2. In SolidCraft, open **Preferences > Tools > Frames > Profile folders** and choose
   **Add Folder…**. Pick this repository's `profiles` folder.
3. Frame Member now lists these profiles, grouped by their folders as categories.

Or copy the folders you want into your own profile folder
(`~/.local/share/solidcraft/frame-profiles` on Linux). Stock lengths are set only where the
source lists a standard length; set your supplier's for the rest.

## Checking it

```bash
python3 check/test_check_profiles.py     # the checker's maths against closed forms
python3 check/check_profiles.py --table  # every profile, with its computed properties
python3 tools/readme_list.py --check     # this README's list matches the profiles
```

All three run on every push and pull request. [docs/checking.md](docs/checking.md) explains what
each check proves and what it can't.

**Confirmed in SolidCraft** (27 November 2026): SolidCraft read all 502 profiles from the folder,
built a member from every one, and its area, mass and second moments agree with the checker's to
rounding. Against the mills' published second moments of area, 366 of 368 sections are within the
published rounding; the two that aren't are explained in [SOURCES.md](SOURCES.md). The procedure and
the record are in [docs/checking.md](docs/checking.md#confirming-in-solidcraft).

## Documentation

| Document | For |
|---|---|
| [docs/format.md](docs/format.md) | The profile file, the section kinds and their dimensions, names, categories, descriptions, stock lengths |
| [docs/maintaining.md](docs/maintaining.md) | Adding sections, finding and reading sources, the import tools, a new catalogue edition, releasing |
| [docs/checking.md](docs/checking.md) | What the checks do and prove, reading a failure, checking in SolidCraft |
| [SOURCES.md](SOURCES.md) | Every source, how it is read, and every departure from it |
| [CONTRIBUTING.md](CONTRIBUTING.md) | The short version, for a pull request |
| [.agents/skills/weldment-profiles/SKILL.md](.agents/skills/weldment-profiles/SKILL.md) | An AI agent's instructions for working on this library |

## Rules for the data

- **Dimensions come from a cited source**, listed in [SOURCES.md](SOURCES.md): a standard, or a
  mill or supplier catalogue. Never from memory, and never left to SolidCraft's defaults.
- **Properties are computed, not copied.** The only published figures kept are each section's mass
  per metre and gross area (in `check/published.csv`, with their source), to check against.
- **A mismatch is fixed by re-reading the source**, never by changing a published figure.
- One profile per file, in the folder of its category.

## Licence

[CC0 1.0](LICENSE): public domain. Use the profiles for anything, no credit needed. Check a
section against your supplier's current data before you rely on it for engineering.
