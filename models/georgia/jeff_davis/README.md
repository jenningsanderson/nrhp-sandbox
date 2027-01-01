# Jeff Davis County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-jeff_davis-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 0
- Index counts: `{"entries": 2, "finished": 1, "held": 1, "queued": 0, "unmatched": 0, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03000591](03000591/README.md) | Pace House | Hazlehurst | `7eea8eb1-5009-4626-96a4-25fd8565ffd8` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/3 = 3.80'}] |
| [80001098](80001098/README.md) | Jeff Davis County Courthouse | Hazelhurst | `2cb67d60-81d6-44a0-b19a-b210ae139539` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/3/2 = 2.60'}] |
