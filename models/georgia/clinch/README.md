# Clinch County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-clinch-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 2, "finished": 0, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [80000994](80000994/README.md) | Clinch County Jail | Homerville | `95773eb6-0fd9-470c-b4df-d87f293b84af` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/4/3 = 3.4'}] |

## Census refs without a sculpt script yet

- 80000993 Clinch County Courthouse — status unmatched, held: merged 1424m2 courthouse+jail+annex footprint
