# Taylor County, West Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-taylor-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 0 · census refs without sculpt: 6
- Index counts: `{"entries": 6, "finished": 0, "held": 0, "queued": 1, "unmatched": 5, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 70000667 Andrews Methodist Church — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 79002601 Jarvis, Anna, House — status unmatched, held: no defensible footprint: nearest candidate 454.6m score 0.0
- 80004043 Clelland House — status unmatched, held: no defensible footprint: nearest candidate 8.7m score 31.3
- 82004330 Grafton National Cemetery — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84003675 Grafton Downtown Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 95000763 Tygart River Reservoir Dam — status unmatched, held: structure: tier S, never forced into a building footprint
