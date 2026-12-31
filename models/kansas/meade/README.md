# Meade County, Kansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `kansas-meade-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 3, "finished": 0, "held": 1, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100012120](100012120/README.md) | Hotel Bunyan | Fowler | `950c069d-3604-4337-b464-56a38a165d3e` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}] |

## Census refs without a sculpt script yet

- 09000030 Fowler Swimming Pool and Bathhouse — status unmatched, held: bathhouse footprint absent; nearest 34.4m size/shape mismatch
- 14001121 Dalton Gang Hideout and Museum — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
