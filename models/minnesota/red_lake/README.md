# Red Lake County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-red_lake-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 2, "finished": 0, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [83000941](83000941/README.md) | Red Lake County Courthouse | Red Lake Falls | `7d3a1172-3dc6-439e-907a-2e8e91b2c56e` | held | HELD | 2.4 |

## Census refs without a sculpt script yet

- 99001386 Clearwater Evangelical Lutheran Church — status unmatched, held: no candidate footprint within 300m of NRHP point
