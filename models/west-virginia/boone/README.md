# Boone County, West Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-boone-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 4, "finished": 0, "held": 0, "queued": 2, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 00000292 Nellis Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 07000779 Madison National Bank — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 13000955 Whitesville School — status unmatched, held: no defensible footprint: nearest candidate 369.0m score 15.9
- 81000596 Boone County Courthouse — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
