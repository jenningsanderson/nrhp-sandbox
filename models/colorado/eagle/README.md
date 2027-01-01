# Eagle County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-eagle-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 11 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 7
- Index counts: `{"entries": 11, "finished": 0, "held": 4, "queued": 0, "unmatched": 7, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [15000059](15000059/README.md) | Notch Mountain Shelter | Minturn | `43f4ad87-68e6-4fdb-80d2-4f5364e01fc7` | held | HELD | 2.8 |
| [15000060](15000060/README.md) | Tigiwon Community House | Minturn | `7c753334-bb06-42e1-b1bb-71db66c41c6e` | held | HELD | 3.0 |
| [15000126](15000126/README.md) | Upper Brush Creek School | Eagle | `36e14e5b-e0ec-4604-a61a-cf48be6102ad` | held | HELD | 3.4 |
| [93000576](93000576/README.md) | 93000576 | — | `2c9ad004-8020-42da-8176-89f1c1b47ee1` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 02001155 Dotsero Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 02001156 Eagle River Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 100009260 Glassier Farmstead — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 77000372 Waterwheel — status unmatched, held: site: tier S, never forced into a building footprint
- 85000204 Red Cliff Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 85001401 State Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001226 Woods Lake Resort — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
