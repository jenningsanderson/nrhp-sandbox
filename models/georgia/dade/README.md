# Dade County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-dade-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 0
- Index counts: `{"entries": 2, "finished": 0, "held": 2, "queued": 0, "unmatched": 0, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100003423](100003423/README.md) | Lookout Mountain Hotel | Lookout Mountain | `fa392ffa-68f2-4cfc-826b-2f242583558c` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/4 = 3.40'}] |
| [80001009](80001009/README.md) | Dade County Courthouse | Trenton | `2371964f-5cea-4e1d-bd68-93ac56a5200f` | held | HELD | [{'label': 'Final', 'scores': '2/3/2/3/4 = 2.80'}] |
