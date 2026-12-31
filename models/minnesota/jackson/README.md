# Jackson County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-jackson-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 5, "finished": 0, "held": 0, "queued": 4, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 77000747 Jackson County Courthouse — status queued, held: matched candidate score 90.0 dist 0.0m area 852.0m2; sculpt in progress this run
- 86003604 Moore, George M., Farmstead — status queued, held: matched candidate score 35.5 dist 4.5m area 82.1m2; sculpt in progress this run
- 87002155 Jackson Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88002082 District No. 92 School — status queued, held: matched candidate score 16.4 dist 23.6m area 107.7m2; sculpt in progress this run
- 89000157 Church of the Sacred Heart (Catholic) — status queued, held: matched candidate score 90.0 dist 0.0m area 726.5m2; sculpt in progress this run
