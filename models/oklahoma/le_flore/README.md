# Le Flore County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-le_flore-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 21 · sculpt scripts: 9 · census refs without sculpt: 12
- Index counts: `{"entries": 21, "finished": 1, "held": 8, "queued": 0, "unmatched": 12, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100005557](100005557/README.md) | Old City Hall, Theater and Masonic Lodge | Heavener | `0bddf92a-48c7-4ddc-bb4b-39892af28e9b` | held | HELD | 3.3 |
| [100005860](100005860/README.md) | Hotel Lowrey | Poteau | `05e2f259-a279-44db-bc26-ee9e733c1905` | held | HELD | 3.3 |
| [77001093](77001093/README.md) | Reynolds, James E., House | Cameron | `2b3c9da9-600b-4854-b383-5e2a89eba6c4` | held | HELD | 3.5 |
| [84003099](84003099/README.md) | LeFlore County Courthouse | Poteau | `5422627b-15a8-4826-8d54-5cf1e2e70ffb` | held | HELD | 3.4 |
| [88001398](88001398/README.md) | Arkoma School | Arkoma | `671d3f79-c6fd-4fa3-a983-29f5a75e048c` | held | HELD | 3.2 |
| [88001403](88001403/README.md) | Poteau Community Building | Poteau | `4c540ec8-9613-4379-af27-720c4ef3ddf6` | finished | PASS | 3.6 |
| [88001405](88001405/README.md) | Shady Point School | Shady Point | `f6fb25c2-0a12-4fda-9fb1-55ea4227ff4a` | held | HELD | 3.2 |
| [88001407](88001407/README.md) | Tucker School | Spiro | `ce2091f3-6317-4944-9612-fe0cfb37c116` | held | HELD | 3.4 |
| [88001408](88001408/README.md) | Williams School | Cameron | `7c12ae3e-2f0f-4e5f-871a-efc33485eea0` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 71000665 Conser, Peter, House — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 72001073 Trahern's Station — status unmatched, held: site: tier S, never forced into a building footprint
- 72001074 Choctaw Agency — status unmatched, held: site: tier S, never forced into a building footprint
- 76001567 Jenson Tunnel — status unmatched, held: structure: tier S, never forced into a building footprint
- 76002155 Old Military Road — status unmatched, held: site: tier S, never forced into a building footprint
- 80004285 Overstreet House — status unmatched, held: no defensible footprint: nearest candidate 90.3m score 0.0
- 80004286 Skullyville County Jail — status unmatched, held: no defensible footprint: nearest candidate 129.0m score 0.0
- 80004287 Terry House — status unmatched, held: no defensible footprint: nearest candidate 285.6m score 0.0
- 88001399 Dog Creek School — status unmatched, held: no candidate footprint within 300m of NRHP point
- 88001402 Twyman Park — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88001404 Poteau School Gymnasium--Auditorium — status unmatched, held: no candidate footprint within 300m of NRHP point
- 88001406 Summerfield School — status unmatched, held: no defensible footprint: nearest candidate 283.0m score 0.0
