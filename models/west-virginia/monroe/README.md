# Monroe County, West Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-monroe-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 25 · sculpt scripts: 0 · census refs without sculpt: 25
- Index counts: `{"entries": 25, "finished": 0, "held": 0, "queued": 9, "unmatched": 16, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 00000777 Sunset Hill — status unmatched, held: no candidate footprint within 300m of NRHP point
- 06000899 Miller--Pence Farm — status unmatched, held: no candidate footprint within 300m of NRHP point
- 100007164 Dry Pond School — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 100009143 Waiteville School — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 70000659 Old Sweet Springs — status unmatched, held: no defensible footprint: nearest candidate 7.7m score 32.3
- 74002016 Rehoboth Church — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 74002017 Spring Valley Farm — status unmatched, held: no defensible footprint: nearest candidate 12.6m score 27.4
- 75001895 Indian Creek Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 76001942 Elmwood — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 77001378 Walnut Grove — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 81000605 Laurel Creek Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 84003634 Estill, Wallace, Sr., House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 85001415 Echols, Brig. Gen. John, House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 85003412 Salt Sulphur Springs Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88001857 Cook's Mill — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 90001844 Union Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 91000452 Lynnside Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 91000453 McNeer House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 91001733 Caperton, William Gaston, Jr., House — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92000901 Spring Valley Farm (Boundary Increase) — status unmatched, held: no defensible footprint: nearest candidate 186.1m score 30.0
- 93000226 Reed's Mill — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 93001358 Byrnside--Beirne--Johnson House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 95000872 Campbell, Clarence, House — status unmatched, held: no defensible footprint: nearest candidate 20.0m score 20.0
- 98001472 Nickell Homestead and Mill — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 99000290 Pickaway — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
