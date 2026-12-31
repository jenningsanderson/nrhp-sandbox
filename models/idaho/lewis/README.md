# Lewis County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-lewis-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 0
- Index counts: `{"entries": 3, "finished": 1, "held": 2, "queued": 0, "unmatched": 0, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [76000677](76000677/README.md) | St. Joseph's Mission | Culdesac | `d6973bf0-fd0c-4d63-91dd-a513b5269272` | finished | PASS | 3.8 |
| [78001082](78001082/README.md) | State Bank of Kamiah | Kamiah | `05e975e3-ed29-4168-a23b-a9e28cf4a06b` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/3/2 = 3.0'}, {'label': 'Final', 'scores': '3/3.5/3.5/3/2 = 3.00'}] |
| [88001446](88001446/README.md) | Bridwell, James F., House | Kamiah | `0b0a960c-ad08-4901-81f9-6fefd6fb2555` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/2 = 3.0'}, {'label': 'Final', 'scores': '4/3.5/3.5/3.5/2 = 3.30'}] |
