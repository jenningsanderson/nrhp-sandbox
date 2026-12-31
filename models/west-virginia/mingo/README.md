# Mingo County, West Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-mingo-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 0 · census refs without sculpt: 8
- Index counts: `{"entries": 8, "finished": 0, "held": 0, "queued": 2, "unmatched": 6, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 02000899 Smith, Elven C., House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 06001045 Williamson Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 11000930 Williamson Field House — status unmatched, held: no defensible footprint: nearest candidate 466.4m score 0.0
- 80004033 Hatfield Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 80004297 Coal House — status unmatched, held: no defensible footprint: nearest candidate 6.5m score 33.5
- 90001989 Price, R. T., House — status unmatched, held: no defensible footprint: nearest candidate 451.4m score 0.0
- 93000303 Matewan Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97000265 Mountaineer Hotel — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
