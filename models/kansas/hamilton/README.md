# Hamilton County, Kansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `kansas-hamilton-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 0
- Index counts: `{"entries": 2, "finished": 2, "held": 0, "queued": 0, "unmatched": 0, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02001700](02001700/README.md) | Menno Community Hall | Kendall | `bfc42afb-fe05-407a-8189-06b31f8a208c` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/4/3 = 3.50'}] |
| [05000008](05000008/README.md) | Northup Theater | Syracuse | `4e66a38d-88a9-471f-ba1f-669a98dcc040` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4/3.5/3.5/3 = 3.50'}] |
