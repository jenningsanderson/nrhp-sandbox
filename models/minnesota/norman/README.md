# Norman County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-norman-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 4, "finished": 1, "held": 2, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [83000923](83000923/README.md) | Norman County Courthouse | Ada | `39d91321-b0eb-4a61-9a0a-5b2fb41cb9eb` | held | HELD | 2.4 |
| [84000236](84000236/README.md) | Congregational Church of Ada | Ada | `ae38614a-c8d4-40c0-a24b-423938c85e26` | held | HELD | 2.6 |
| [98000154](98000154/README.md) | Ada Village Hall | Ada | `4edde44d-102e-40c2-8d19-1b42beaa0855` | finished | PASS | 3.5 |

## Census refs without a sculpt script yet

- 99001269 Zion Lutheran Church — status unmatched, held: no candidate footprint within 300m of NRHP point
