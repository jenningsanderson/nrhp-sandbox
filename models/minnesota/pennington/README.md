# Pennington County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-pennington-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 4, "finished": 0, "held": 3, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100005247](100005247/README.md) | Thief River Falls Auditorium and Municipal Building | Thief River Falls | `a0568842-06fd-46fc-aad9-89252258e096` | held | HELD | 2.3 |
| [83003763](83003763/README.md) | Thief River Falls Public Library | Thief River Falls | `6d41fad4-c044-47dc-85fe-9e3c878436c2` | held | HELD | 2.6 |
| [95000852](95000852/README.md) | Minneapolis St. Paul and Sault Ste. Marie Depot | Thief River Falls | `aa015045-9c6f-4795-b4d6-e2924c0d2136` | held | HELD | 2.3 |

## Census refs without a sculpt script yet

- 90002202 Red River Trail:  Goose Lake Swamp Section — status unmatched, held: site: tier S, never forced into a building footprint
