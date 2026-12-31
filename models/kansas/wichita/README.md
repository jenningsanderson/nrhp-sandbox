# Wichita County, Kansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `kansas-wichita-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 0
- Index counts: `{"entries": 2, "finished": 2, "held": 0, "queued": 0, "unmatched": 0, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100003427](100003427/README.md) | Municipal Auditorium and City Hall | Leoti | `ee45fc48-6ee1-49e3-a52d-f8269e120385` | finished | PASS | 3.8 |
| [14000351](14000351/README.md) | Washington, William B. and Julia, House | Leoti | `3ebcd2e2-1fb0-4978-9e88-857b207d11f1` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/4 = 3.60'}] |
