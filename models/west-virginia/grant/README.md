# Grant County, West Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-grant-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 0 · census refs without sculpt: 7
- Index counts: `{"entries": 7, "finished": 0, "held": 0, "queued": 3, "unmatched": 4, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 05001008 Gormania Presbyterian Church — status unmatched, held: no defensible footprint: nearest candidate 429.5m score 0.0
- 70000653 Fairfax Stone Site — status unmatched, held: site: tier S, never forced into a building footprint
- 75001885 Snyder, Noah, Farm — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 75001886 Manor, The — status unmatched, held: no defensible footprint: nearest candidate 14.6m score 25.4
- 79003306 Grant County Courthouse — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 86000776 Hermitage Motor Inn — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 93000490 Rohrbaugh Cabin — status unmatched, held: no defensible footprint: nearest candidate 341.0m score 0.0
