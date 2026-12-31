# Braxton County, West Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-braxton-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 9 · sculpt scripts: 0 · census refs without sculpt: 9
- Index counts: `{"entries": 9, "finished": 0, "held": 0, "queued": 5, "unmatched": 4, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 04000356 Haymond, William Edgar, House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 06000902 Smith, Michael, House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 79002570 Old Sutton High School — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 84003510 Cunningham House and Outbuildings — status unmatched, held: no candidate footprint within 300m of NRHP point
- 84003518 Windy Run Grade School — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 87001059 Sutton Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94000215 Gassaway Depot — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 95000254 Burnsville Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 98001430 Weston and Gauley Bridge Turnpike — status unmatched, held: site: tier S, never forced into a building footprint
