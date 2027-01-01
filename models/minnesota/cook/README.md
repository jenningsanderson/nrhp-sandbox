# Cook County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-cook-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 12 · sculpt scripts: 7 · packages built: 7 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 12, "finished": 0, "held": 7, "queued": 0, "unmatched": 5, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [78001528](78001528/README.md) | Lightkeeper's House | Grand Marais | `c2dcdc4c-cb43-4f1f-a25e-06681fece9b1` | held | HELD | 2.0 |
| [82000558](82000558/README.md) | Naniboujou Club Lodge | Grand Marais | `15b05117-caed-4bbd-9d06-9f955640cb2a` | held | HELD | 2.2 |
| [85003032](85003032/README.md) | Clearwater Lodge | Grand Marais | `581a4352-bbbc-4d8b-b6ee-3589f01d9679` | held | HELD | 2.4 |
| [86001548](86001548/README.md) | Bally Blacksmith Shop | Grand Marais | `52da582d-28b9-4efa-b4e5-e8f6fae9f3d8` | held | HELD | 2.6 |
| [86002119](86002119/README.md) | Church of St. Francis Xavier--Catholic | Grand Marais | `c28820be-deb9-4cd2-91f7-d22d030942e4` | held | HELD | 2.8 |
| [86002120](86002120/README.md) | Schroeder Lumber Company Bunkhouse | Schroeder | `029d4998-c13f-4e63-8835-c446f4293360` | held | HELD | 2.6 |
| [86002904](86002904/README.md) | Scott, Jim, Fishhouse | Grand Marais | `bb3de18b-b98a-4e2c-a03f-558f7c7ec17d` | held | HELD | 2.2 |

## Census refs without a sculpt script yet

- 03000733 Cascade River Wayside — status unmatched, held: site: tier S, never forced into a building footprint
- 07000599 Chik Wauk Lodge — status unmatched, held: no candidates; photos not digitized
- 66000111 Grand Portage National Monument — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74001012 Height of Land — status unmatched, held: site: tier S, never forced into a building footprint
- 83000902 Cook County Courthouse — status unmatched, held: nearest 162m2 too shallow/small; next named apartments; no defensible footprint
