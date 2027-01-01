# Clay County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-clay-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 9 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 9, "finished": 0, "held": 5, "queued": 0, "unmatched": 4, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00001652](00001652/README.md) | Logan Center School No.5 | Dickens | `f11ad51f-3caa-4746-a643-1399966137b7` | held | HELD | 3.1 |
| [10000002](10000002/README.md) | Spencer High School and Auditorium | Spencer | `7f7fa961-6e41-43f8-9760-64638a7f53d8` | held | HELD | 2.8 |
| [81000229](81000229/README.md) | Clay County Courthouse | Spencer | `6cca81c9-e2e8-4a80-bf25-839764bffe36` | held | HELD | 3.4 |
| [84001214](84001214/README.md) | Adams-Higgins House | Spencer | `4dd4573a-e4f1-48e7-abb7-60644440fce4` | held | HELD | 2.9 |
| [93000897](93000897/README.md) | Kirchner, Philip and Anna Parrish, Log House | Peterson | `4f9f493b-4fb3-484d-974c-b4da54053ec1` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 04001322 Grand Avenue Historic Commercial District — status unmatched, held: district: census only, contributing buildings not individually matched this run
- 14000212 North Grand Avenue Residential Historic District — status unmatched, held: district: census only, contributing buildings not individually matched this run
- 90001677 Wanata State Park Picnic Shelter — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 98000810 Little Sioux River Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
