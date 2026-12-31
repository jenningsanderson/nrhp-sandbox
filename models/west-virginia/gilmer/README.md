# Gilmer County, West Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-gilmer-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 10 · sculpt scripts: 0 · census refs without sculpt: 10
- Index counts: `{"entries": 10, "finished": 0, "held": 0, "queued": 4, "unmatched": 6, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 79002575 Job's Temple — status unmatched, held: no defensible footprint: nearest candidate 84.6m score 25.0
- 91001012 Little Kanawha Valley Bank — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 91001729 Arbuckle, John E., House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 94000210 Cedarville School — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 97000783 Duck Run Cable Suspension Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 98001465 Gilmer County Poor Farm Infirmary — status unmatched, held: no defensible footprint: nearest candidate 191.7m score 14.9
- 98001469 Ruddell General Store — status unmatched, held: no defensible footprint: nearest candidate 8.3m score 31.7
- 98001476 Stouts Mill Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 98001477 Glenville Truss Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 98001480 Whiting House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
