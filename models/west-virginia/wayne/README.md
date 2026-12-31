# Wayne County, West Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-wayne-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 0 · census refs without sculpt: 8
- Index counts: `{"entries": 8, "finished": 0, "held": 0, "queued": 3, "unmatched": 5, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 02001531 Camp Mad Anthony Wayne — status unmatched, held: no candidate footprint within 300m of NRHP point
- 100001903 Fort Gay High School — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 100005826 First Congregational Church of Ceredo — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 100008825 Dunlow Norfolk & Western Railway Depot — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 100009543 Stark, Henry and Julia Hoard, House — status unmatched, held: no defensible footprint: nearest candidate 27.9m score 12.1
- 100010185 Wayne County World War I Memorial — status unmatched, held: object: tier S, never forced into a building footprint
- 83003254 Ramsdell, Z. D., House — status unmatched, held: no defensible footprint: nearest candidate 11.1m score 28.9
- 89000180 Miller, Joseph S., House — status unmatched, held: no defensible footprint: nearest candidate 33.8m score 6.2
