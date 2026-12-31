# Wyoming County, West Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-wyoming-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 4, "finished": 0, "held": 0, "queued": 3, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 10000168 Wyco Church — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 79002607 Wyoming County Courthouse and Jail — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 90001775 Itmann Company Store and Office — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 93001233 Mullens Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
