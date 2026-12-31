# Upshur County, West Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-upshur-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 0 · census refs without sculpt: 7
- Index counts: `{"entries": 7, "finished": 0, "held": 0, "queued": 4, "unmatched": 3, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 09001196 Downtown Buckhannon Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 12000225 Buckhannon Central Residential Historical District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74002020 French Creek Presbyterian Church — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 83003253 Agnes Howard Hall — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 92000898 Southern Methodist Church Building — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 93000619 Post, William, Mansion — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 97001414 Fidler's Mill — status unmatched, held: no defensible footprint: nearest candidate 372.2m score 0.0
