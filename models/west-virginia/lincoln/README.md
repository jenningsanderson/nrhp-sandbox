# Lincoln County, West Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-lincoln-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 2, "finished": 0, "held": 0, "queued": 1, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 15000842 Lincoln National Bank — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 80004029 Holley Hills Estate — status unmatched, held: no defensible footprint: nearest candidate 105.2m score 0.0
