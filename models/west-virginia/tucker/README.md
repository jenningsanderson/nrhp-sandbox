# Tucker County, West Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-tucker-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 10 · sculpt scripts: 0 · census refs without sculpt: 10
- Index counts: `{"entries": 10, "finished": 0, "held": 0, "queued": 6, "unmatched": 4, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 01001333 St. George Academy — status unmatched, held: no defensible footprint: nearest candidate 8.6m score 31.4
- 09001195 Meyer, Herman August, House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 100005315 National Bank of Davis — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 10000579 Tucker County Bank Building — status unmatched, held: no defensible footprint: nearest candidate 188.7m score 25.0
- 100007612 Buxton and Landstreet Company Store — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 11000733 Davis Coal and Coke Company Administrative Building — status unmatched, held: no defensible footprint: nearest candidate 486.0m score 0.0
- 79002602 Cottrill Opera House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 84003680 Tucker County Courthouse and Jail — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 96000444 Western Maryland Depot — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 98001072 Thomas Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
