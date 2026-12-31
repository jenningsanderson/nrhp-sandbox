# Grant County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-grant-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 6, "finished": 2, "held": 0, "queued": 0, "unmatched": 4, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [10000622](10000622/README.md) | Pond Creek Masonic Lodge | Pond Creek | `46916914-4d82-47f5-bfe9-f53b49e0d7b5` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/4 = 3.60'}] |
| [84003027](84003027/README.md) | Grant County Courthouse | Medford | `07db608a-3c7b-4782-b106-e1821413bb42` | finished | PASS | 3.7 |

## Census refs without a sculpt script yet

- 02000655 Bank of Nashville — status unmatched, held: no defensible footprint: nearest candidate 34.1m score 5.9
- 84003024 Deer Creek General Merchandise Store — status unmatched, held: no defensible footprint: nearest candidate 25.2m score 14.8
- 88001368 Medford Bathhouse and Swimming Pool — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001369 Dayton School — status unmatched, held: no defensible footprint: nearest candidate 9.7m score 30.3
