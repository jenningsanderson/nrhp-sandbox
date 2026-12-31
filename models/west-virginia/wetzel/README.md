# Wetzel County, West Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-wetzel-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 4, "finished": 0, "held": 0, "queued": 1, "unmatched": 3, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 81000609 Fish Creek Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88000675 New Martinsville Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88000677 North Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97000787 War Memorial Building — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
