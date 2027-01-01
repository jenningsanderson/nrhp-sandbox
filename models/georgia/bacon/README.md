# Bacon County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-bacon-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 0
- Index counts: `{"entries": 4, "finished": 2, "held": 2, "queued": 0, "unmatched": 0, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [07001307](07001307/README.md) | Bacon County School | Alma | `72fc4186-0720-4161-ad7a-95bb9d273f9b` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/5 = 3.60'}] |
| [80000967](80000967/README.md) | Bacon County Courthouse | Alma | `bebc61e3-7970-4d35-9afd-0ed16312c29c` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/4/2 = 3.20'}] |
| [83000182](83000182/README.md) | Alma Depot | Alma | `88430f2e-f255-4cc0-85f6-771804c2a9c4` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}] |
| [87001238](87001238/README.md) | Rabinowitz Building | Alma | `e4d7a5de-e49c-4172-ad6a-89bccebd4ab2` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/3/4 = 3.60'}] |
