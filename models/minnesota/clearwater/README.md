# Clearwater County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-clearwater-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 2, "finished": 0, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [88000593](88000593/README.md) | Gran Evangelical Lutheran Church | Bagley | `9c1ad620-630c-43df-8c84-81b12f574b29` | held | HELD | 2.2 |

## Census refs without a sculpt script yet

- 73000972 Itasca State Park — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
