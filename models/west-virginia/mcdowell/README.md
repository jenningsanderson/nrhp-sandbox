# McDowell County, West Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-mcdowell-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 18 · sculpt scripts: 0 · census refs without sculpt: 18
- Index counts: `{"entries": 18, "finished": 0, "held": 0, "queued": 10, "unmatched": 8, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 05000399 Ashland Company Store — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 100012518 Henrietta Dismukes Hospital Nurses Home — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 79003256 McDowell County Courthouse — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 92000305 Welch Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92000306 Jones, James Ellwood, House — status unmatched, held: no candidate footprint within 300m of NRHP point
- 92000321 Empire Coal Company Store — status unmatched, held: no defensible footprint: nearest candidate 131.0m score 0.0
- 92000322 Peerless Coal Company Store — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 92000323 Algoma Coal and Coke Company Store — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 92000324 Pocahontas Fuel Company Store — status unmatched, held: no defensible footprint: nearest candidate 70.0m score 0.0
- 92000325 Page Coal and Coke Company Store — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 92000326 Pocahontas Fuel Company Store and Office Buildings — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 92000327 U.S. Coal and Coke Company — status unmatched, held: no defensible footprint: nearest candidate 36.8m score 3.2
- 92000328 Carter Coal Company Store — status unmatched, held: no defensible footprint: nearest candidate 23.6m score 16.4
- 92000329 Carter Coal Company Store — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 92000330 Pocahontas Fuel Company Store — status unmatched, held: no defensible footprint: nearest candidate 20.1m score 19.9
- 92000331 Houston Coal Company Store — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 92000900 Lincoln, John J., House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 93000227 World War Memorial — status unmatched, held: site: tier S, never forced into a building footprint
