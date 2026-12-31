# Cheyenne County, Kansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `kansas-cheyenne-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 3, "finished": 2, "held": 0, "queued": 0, "unmatched": 1, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02000391](02000391/README.md) | Cheyenne County Courthouse | St. Francis | `0dfec9ca-ce5c-40af-9c1b-3cf1e2a263aa` | finished | PASS | 4.2 |
| [07001223](07001223/README.md) | Hickert, Henry Building | Bird City | `0eb1057a-8faa-409a-86b6-c5b99f56fb2b` | finished | PASS | [{'label': 'Final', 'scores': '4/3.5/3.5/3.5/4 = 3.70'}] |

## Census refs without a sculpt script yet

- 08000645 St. Francis City Park — status unmatched, held: site: tier S, never forced into a building footprint
