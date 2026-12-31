# Mineral County, West Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-mineral-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 11 · sculpt scripts: 0 · census refs without sculpt: 11
- Index counts: `{"entries": 11, "finished": 0, "held": 0, "queued": 4, "unmatched": 7, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 00000776 Stewart's Tavern — status unmatched, held: no defensible footprint: nearest candidate 133.3m score 15.0
- 02000900 Carskadon, Thomas R., House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 05001005 Mineral County Courthouse — status unmatched, held: no defensible footprint: nearest candidate 7.4m score 32.6
- 06000655 Travelers Rest — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 08001239 Davis, Henry Glassaway, House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 70000657 Fort Ashby — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 79002592 Vandiver-Trout-Clause House — status unmatched, held: no defensible footprint: nearest candidate 6.4m score 33.6
- 87000487 Carskadon House — status unmatched, held: no defensible footprint: nearest candidate 327.1m score 0.0
- 92001631 Fairview — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92001660 Burlington Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 96001569 Fort Hill — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
