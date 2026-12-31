# Tyler County, West Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-tyler-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 10 · sculpt scripts: 0 · census refs without sculpt: 10
- Index counts: `{"entries": 10, "finished": 0, "held": 0, "queued": 2, "unmatched": 8, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 72001292 Sistersville City Hall — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 72001293 Wells Inn — status unmatched, held: no defensible footprint: nearest candidate 170.0m score 25.0
- 73001924 Durham, E. A., House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 75001899 Sistersville Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80004044 Tyler County Courthouse and Jail — status unmatched, held: no defensible footprint: nearest candidate 15.5m score 24.5
- 86000054 Wells--Schaff House — status unmatched, held: no defensible footprint: nearest candidate 26.9m score 13.1
- 87001176 Wells, William, House — status unmatched, held: no defensible footprint: nearest candidate 19.3m score 20.7
- 91000447 Wells--Twyford House — status unmatched, held: no defensible footprint: nearest candidate 17.3m score 22.7
- 93000613 Middlebourne Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 99001404 Friendly City Building and Jail — status unmatched, held: no defensible footprint: nearest candidate 37.3m score 2.7
