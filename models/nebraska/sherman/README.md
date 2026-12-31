# Sherman County, Nebraska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `nebraska-sherman-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 0
- Index counts: `{"entries": 3, "finished": 2, "held": 1, "queued": 0, "unmatched": 0, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02000770](02000770/README.md) | Frederick Hotel | Loup City | `b63df942-3795-4c8a-8a76-234ce80180ad` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2 = 3.2'}] |
| [07001326](07001326/README.md) | Loup City Township Carnegie Library | Loup City | `4c8245f3-5a4e-4ebd-8ced-48575d1544e3` | finished | PASS | 3.7 |
| [89002225](89002225/README.md) | Sherman County Courthouse | Loup City | `fb66084a-1b19-41aa-bd44-98c2fd12636f` | finished | PASS | 3.9 |
