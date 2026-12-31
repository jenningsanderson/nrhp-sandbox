# Greer County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-greer-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 6, "finished": 1, "held": 3, "queued": 0, "unmatched": 2, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [07000520](07000520/README.md) | Hotel Franklin | Mangum | `603efc0b-9439-4e26-b39b-d2cf88551069` | finished | PASS | 3.8 |
| [85000682](85000682/README.md) | Greer County Courthouse | Mangum | `547fd7bf-9fa4-44f7-be0b-9c51d62b4ee4` | held | HELD | 3.4 |
| [94000278](94000278/README.md) | Mangum Armory | Mangum | `9a215043-97f1-41ba-a3d3-040b87abdcaf` | held | HELD | 3.4 |
| [95000236](95000236/README.md) | Mangum Community Building | Mangum | `bfbd8169-917c-4638-9c0a-e1d32f72f3b7` | held | HELD | 3.0 |

## Census refs without a sculpt script yet

- 08000150 Jay Buckle Springs — status unmatched, held: site: tier S, never forced into a building footprint
- 09000976 Downtown Mangum Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
