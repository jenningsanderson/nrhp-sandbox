# Love County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-love-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 4, "finished": 1, "held": 2, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [07000913](07000913/README.md) | Santa Fe Depot | Marietta | `020f69cc-8b1b-4386-ae26-5e9d67b61fa7` | held | PASS | 3.8 |
| [07000916](07000916/README.md) | Love County Jail and Sheriff's Residence | Marietta | `59716bda-1cd4-415c-9153-c50ac5b72de1` | finished | PASS | 3.8 |
| [84003148](84003148/README.md) | Love County Courthouse | Marietta | `71dbfb36-af93-448a-8dab-e52001fe9de4` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/3/2 = 3.00'}] |

## Census refs without a sculpt script yet

- 71000667 Washington, Bill, Ranchhouse — status unmatched, held: no defensible footprint: nearest candidate 241.3m score 0.0
