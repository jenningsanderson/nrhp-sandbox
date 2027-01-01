# Schley County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-schley-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 2, "finished": 0, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [80001230](80001230/README.md) | Schley County Courthouse | Ellaville | `cff07812-8a3b-4fac-b39e-babf22a0e481` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/3/3 = 3.20'}] |

## Census refs without a sculpt script yet

- 01001432 Woodall--Patton House and Post Office — status unmatched, held: no defensible house footprint; nearest smokehouse-sized, others >=154m; likely demolished/missing
