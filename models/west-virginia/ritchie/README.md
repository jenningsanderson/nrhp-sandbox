# Ritchie County, West Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-ritchie-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 0 · census refs without sculpt: 6
- Index counts: `{"entries": 6, "finished": 0, "held": 0, "queued": 3, "unmatched": 3, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 04000916 Ritchie County Courthouse — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 07000242 Pennsboro B&O Depot — status unmatched, held: no defensible footprint: nearest candidate 11.8m score 28.2
- 11000558 Harrisville Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78002811 Old Stone House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 96000986 Bank of Cairo — status unmatched, held: no defensible footprint: nearest candidate 29.0m score 11.0
- 96001570 Harrisville Grade School — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
