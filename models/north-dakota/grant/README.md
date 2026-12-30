# Grant County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-grant-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 0
- Index counts: `{"entries": 3, "finished": 2, "held": 1, "queued": 0, "unmatched": 0, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [09000530](09000530/README.md) | Evangelisch Lutheraner Dreieinigkeit Gemeinde | New Leipzig | `d35c9cc8-49cf-4e4d-aa55-00f605945dad` | finished | PASS | 3.6 |
| [80002915](80002915/README.md) | Carson Roller Mill | Carson | `2d152d13-587a-4da2-8929-d8729b999ef2` | held | HELD | 3.4 |
| [91001924](91001924/README.md) | Hope Lutheran Church | Elgin | `8ed1689f-9500-44f2-a73d-eb84e8d30a2b` | finished | PASS | 3.9 |
