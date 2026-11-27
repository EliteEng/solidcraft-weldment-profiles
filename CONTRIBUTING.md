# Adding sections

The full guides are [docs/format.md](docs/format.md), [docs/maintaining.md](docs/maintaining.md) and
[docs/checking.md](docs/checking.md). In short:

1. **Pick the source.** Add it to [SOURCES.md](SOURCES.md) if it isn't there: title, edition or date,
   publisher, and a short id.
2. **Write one file per section** in `profiles/<Category>/<Name>.json`, using SolidCraft's frame
   profile format and one of its built-in kinds:

   | Kind | Dimensions (mm) |
   |---|---|
   | `channel` | `height`, `width`, `web`, `flange`; optional `root_radius`, `toe_radius` |
   | `i_beam` | `height`, `width`, `web`, `flange`; optional `root_radius` |
   | `angle` | `width`, `height`, `thickness`; optional `root_radius`, `toe_radius` |
   | `rect_tube` | `width`, `height`, `wall`; optional `outer_radius`, `inner_radius` |
   | `round_tube` | `diameter`, `wall` |
   | `bar` | `width`, `height`; optional `corner_radius` |
   | `round_bar` | `diameter` |

   Give every radius the source gives (SolidCraft's defaults are guesses). Write lengths as text
   with their unit, such as `"12 mm"`. Set `category` to the folder's name, a `description`
   (size, standard, grade, mass per metre) and the usual `stock_length`.

   ```json
   {
     "format": "solidcraft-frame-profiles/1",
     "profiles": [
       {
         "name": "200PFC",
         "category": ["Parallel Flange Channel"],
         "section": {
           "source": "built_in",
           "profile": { "kind": "channel", "height": "200 mm", "width": "75 mm", "web": "6 mm", "flange": "12 mm", "root_radius": "12 mm" }
         },
         "description": "200 x 75 PFC, AS/NZS 3679.1 Grade 300, 22.9 kg/m",
         "stock_length": "12 m"
       }
     ]
   }
   ```

3. **Add its published figures** to `check/published.csv`: `name,source,mass_kg_m,area_mm2`,
   written as the source writes them (the mass's decimals set its tolerance; an area is taken to
   three significant figures). Leave a figure empty where the source has none, or where it is a
   nominal label rather than a mass (a UB's or UC's kg/m), and say why in SOURCES.md.
4. **Run the checks** and fix any mismatch by re-reading the source, never by changing a published
   figure. Then refresh the README's section list:

   ```bash
   python3 check/test_check_profiles.py
   python3 check/check_profiles.py --table
   python3 tools/readme_list.py
   ```

A section kind the checker can't build yet (taper flange channels) needs its outline added to
`check/check_profiles.py` first, with a closed-form test. Taper flange beams have no SolidCraft kind
and are left out.
