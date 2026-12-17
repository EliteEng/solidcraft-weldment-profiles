# The profile files

Every section is one file, `profiles/<Category>/<Name>.json`, in SolidCraft's frame profile format.
SolidCraft reads the whole `profiles` folder as a profile folder: each subfolder is a category
(up to three levels deep), each file a profile in it.

```json
{
  "format": "solidcraft-frame-profiles/1",
  "profiles": [
    {
      "name": "150x90x10UA",
      "category": ["Unequal Angle"],
      "section": {
        "source": "built_in",
        "profile": {
          "kind": "angle",
          "width": "150 mm",
          "height": "90 mm",
          "thickness": "9.5 mm",
          "root_radius": "10.0 mm",
          "toe_radius": "5.0 mm"
        }
      },
      "description": "150 x 90 x 10 UA (9.5 mm actual), AS/NZS 3679.1-300, 17.3 kg/m",
      "stock_length": "12 m",
      "material": "AS/NZS 3679.1-300"
    }
  ],
  "materials": [
    {"name": "AS/NZS 3679.1-300", "density_g_cm3": 7.85}
  ]
}
```

| Field | Rule |
|---|---|
| `format` | Always `solidcraft-frame-profiles/1`. |
| `name` | The designation as sold, no spaces (see Names below). Unique across the library. |
| `category` | A one-item list, the folder's name. The checker fails a file whose category and folder differ. |
| `section.source` | Always `built_in`: one of SolidCraft's section kinds, never a drawn sketch. |
| `section.profile` | The kind and its dimensions, below. Every length as text with its unit, `"12 mm"`. |
| `description` | Size, standard, grade where the source ties one to the section, and the published mass: what someone picking from a list wants to read. No empty figure. |
| `stock_length` | A standard length the source lists (`"12 m"`), else left out. |
| `material` | The grade, exactly as the description prints it (`"AS/NZS 1163 C350L0"`). A member made from the profile is made of it, and weighed with it. Left out where the source gives no grade (schedule pipe). |
| `materials` | In the file, beside `profiles`: each material a profile names, with its density (`7.85` g/cm³, carbon steel). A design that hasn't got the material gets it when the profile is imported. |

SolidCraft refuses a profile with a field it doesn't know (`deny_unknown_fields`), so nothing else
goes in a file. Published figures for checking live in `check/published.csv`.

## Section kinds

These are SolidCraft's built-in kinds. Write every dimension the source gives, the radii above
all: SolidCraft's defaults for a missing radius are general guesses, not the mill's.

| Kind | Used for | Dimensions | SolidCraft's limits |
|---|---|---|---|
| `i_beam` | UB, UC (parallel flanges) | `height` d, `width` bf, `flange` tf, `web` tw, `root_radius` r1 | 2 tf < d, tw < bf, r1 ≤ (bf − tw)/2, 2 r1 ≤ d − 2 tf |
| `channel` | PFC | `height` d, `width` bf, `flange` tf, `web` tw, `root_radius` r1, `toe_radius` r2 (PFC: none) | r1 + r2 ≤ bf − tw, 2 r1 ≤ d − 2 tf, r2 ≤ tf |
| `angle` | EA, UA | `width` (long leg, along x), `height`, `thickness` t (actual), `root_radius` r1, `toe_radius` r2 | t < the shorter leg, r2 ≤ t, r1 + r2 ≤ shorter leg − t |
| `rect_tube` | SHS, RHS | `height` d, `width` b, `wall` t, `outer_radius`, `inner_radius` | 2t < the smaller side, radii fit inside |
| `round_tube` | CHS, pipe | `diameter` (outside), `wall` | 2 × wall < diameter |
| `bar` | Flat bar, square bar | `width`, `height`, optional `corner_radius` | 2 × radius ≤ the smaller side |
| `round_bar` | Round bar | `diameter` | |

`channel` also takes a `flange_slope` for taper flange channels; the checker doesn't build those
yet, and the library has none. Taper flange beams have no SolidCraft kind (its I beam has parallel
flanges only) and are left out.

### Where the dimensions come from, per family

- **UB, UC, PFC**: the catalogue's d, bf, tf, tw and r1 columns.
- **EA, UA**: the leg sizes, the *actual* thickness (not the nominal one in the designation) and the
  root and toe radii r1 and r2. For an unequal angle the long leg is `width`.
- **SHS, RHS**: d, b and t from the table; corner radii by AS/NZS 1163 as the hollow section tables
  use them: t ≤ 3.0 mm gives an outer radius of 2.0t and an inner one of 1.0t; a thicker wall 2.5t
  and 1.5t. Write both radii in every file.
- **CHS and pipe**: outside diameter and wall.
- **Flats, squares, rounds**: the nominal size; no corner radius (the catalogue gives none, and its
  masses are of the sharp section).

## Names

| Family | Pattern | Example |
|---|---|---|
| Universal beam / column | `<series>UB<kg/m>`, `<series>UC<kg/m>` | `310UB40.4`, `150UC23.4` |
| Parallel flange channel | `<depth>PFC` | `200PFC` |
| Equal / unequal angle | `<leg>x<leg>x<nominal t>EA`, `...UA` | `75x75x6EA`, `150x90x10UA` |
| Square / rectangular hollow | `<d>x<b>x<t>SHS`, `...RHS`, t with one decimal | `100x100x5.0SHS`, `150x50x3.0RHS` |
| Circular hollow | `<OD>x<t>CHS`, both with one decimal | `88.9x5.0CHS` |
| Pipe (a CHS sold by nominal bore) | `<DN>NB-<class>-PIPE`, class `XLT`, `LT`, `MED`, `HVY` or `XHVY` (AS 1074 Extra Light to Extra Heavy) | `25NB-MED-PIPE` |
| Flat / square / round bar | `<w>x<t>FL`, `<size>SQ`, `<d>RB` | `50x6FL`, `20SQ`, `20RB` |
| Schedule pipe | `DN<size>SCH<schedule>` | `DN50SCH40` |

Write the numbers as the source prints them (`310UB40.4`, `100UC14.8`). A new family gets a
pattern here before its first file.

## Categories

One folder per family: `Universal Beam`, `Universal Column`, `Parallel Flange Channel`,
`Equal Angle`, `Unequal Angle`, `Square Hollow Section`, `Rectangular Hollow Section`,
`Circular Hollow Section`, `Flat Bar`, `Square Bar`, `Round Bar`, `Schedule Pipe`. Another
country's sizes would go one level up, in a folder per standard (for example
`EN 10365/IPE`), so Australian users keep their flat list.

## Stock lengths

Only a length the source lists as standard (for the hot rolled catalogue, Table 2's dots, not its
"by enquiry" marks). Today: 12 m for UB, UC, PFC, 90 EA and larger, 150 x 100 and 150 x 90 UA;
9 m for 50 to 75 EA; 6 m for flats, squares and rounds. Hollow sections take the length Austube's
Product Availability Guide packs them in (6.5 m, 8 m or 12 m), the shorter where it lists two.
Everything else is left out, for each user to set their supplier's.

## Pipe names

A CHS that Austube's Product Availability Guide sells as pipe, by nominal bore and AS 1074 wall
class, is named that way (`25NB-MED-PIPE`), its description starting with the same in words and
then its OD x t (`25NB Medium pipe, 33.7 x 3.2 CHS, ...`). Every other CHS keeps its OD x t name.
