# Johnson County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-johnson-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 0
- Index counts: `{"entries": 2, "finished": 1, "held": 1, "queued": 0, "unmatched": 0, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [78000993](78000993/README.md) | Grice Inn | Wrightsville | `d6167081-907e-4665-9798-a96a2a1dd0b8` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/3/3 = 3.60'}] |
| [80001101](80001101/README.md) | Johnson County Courthouse | Wrightsville | `bbea8709-199c-4f8f-9014-1df06a9345b4` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/3/4 = 3.40'}] |
