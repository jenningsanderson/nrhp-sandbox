# Pleasants County, West-Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-pleasants-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 0
- Index counts: `{"entries": 2, "finished": 1, "held": 1, "queued": 0, "unmatched": 0, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [04000917](04000917/README.md) | Pleasants County Courthouse | St. Marys | `c12f7000-62d1-412b-b6ca-3991369df6cf` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/4.0 = 3.60'}] |
| [80004037](80004037/README.md) | Cain House | St. Marys | `ff6a698a-0397-47de-8fe9-6d89d50b8960` | held | HELD | [{'label': 'Final', 'scores': '3.0/2.5/2.5/3.5/3.0 = 2.90'}, {'label': 'Final', 'scores': '3.0/3.5/3.0/3.5/3.5 = 3.30'}] |
