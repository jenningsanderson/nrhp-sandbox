# Norman County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-norman-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 4, "finished": 0, "held": 0, "queued": 3, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 83000923 Norman County Courthouse — status queued, held: matched candidate score 46.4 dist 18.6m area 687.9m2; sculpt in progress this run
- 84000236 Congregational Church of Ada — status queued, held: matched candidate score 34.2 dist 5.8m area 218.7m2; sculpt in progress this run
- 98000154 Ada Village Hall — status queued, held: matched candidate score 20.7 dist 19.3m area 247.2m2; sculpt in progress this run
- 99001269 Zion Lutheran Church — status unmatched, held: no candidate footprint within 300m of NRHP point
