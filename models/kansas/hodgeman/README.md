# Hodgeman County, Kansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `kansas-hodgeman-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 4, "finished": 1, "held": 2, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02000429](02000429/README.md) | Hodgeman County Courthouse | Jetmore | `87c73c89-0806-4f63-8026-0ee7ed063ca4` | finished | PASS | 3.8 |
| [15000144](15000144/README.md) | St. Mary's Catholic Church | Kinsley | `8871dcb9-9bb5-43c5-bef6-de1488ffc9e4` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/3 = 3.20'}] |
| [73000759](73000759/README.md) | Haun, T. S., House | Jetmore | `defd1b93-85fc-49b4-ba89-322a39f327ab` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/4/2 = 2.80'}] |

## Census refs without a sculpt script yet

- 85001424 Hackberry Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
