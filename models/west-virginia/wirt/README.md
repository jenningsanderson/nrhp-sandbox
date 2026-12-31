# Wirt County, West Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-wirt-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 0 · census refs without sculpt: 6
- Index counts: `{"entries": 6, "finished": 0, "held": 0, "queued": 3, "unmatched": 3, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 04000918 Wirt County Courthouse — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 71000884 Burning Springs Complex — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74002021 Beauchamp-Newman House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 82004332 Ruble Church — status unmatched, held: no defensible footprint: nearest candidate 13.7m score 26.3
- 86003232 Kanawha Hotel — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 89001781 Buffalo Church — status unmatched, held: no candidate footprint within 300m of NRHP point
