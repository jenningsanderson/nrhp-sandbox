# Mason County, West Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-mason-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 14 · sculpt scripts: 0 · census refs without sculpt: 14
- Index counts: `{"entries": 14, "finished": 0, "held": 0, "queued": 1, "unmatched": 13, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 00000251 Maplewood — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 00000778 McCausland, Gen. John, House (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 03001061 Smithland Farm — status unmatched, held: no candidate footprint within 300m of NRHP point
- 100012516 Wilson Mail Pouch Barn — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 70000656 Point Pleasant Battleground — status unmatched, held: site: tier S, never forced into a building footprint
- 79002589 Shumaker-Lewis House — status unmatched, held: no defensible footprint: nearest candidate 16.8m score 23.2
- 79002590 Lewis-Capehart-Roseberry House — status unmatched, held: no defensible footprint: nearest candidate 10.3m score 29.7
- 80004031 McCausland, Gen. John, House — status unmatched, held: no defensible footprint: nearest candidate 39.0m score 1.0
- 83003243 Powell--Redmond House — status unmatched, held: no defensible footprint: nearest candidate 17.6m score 22.4
- 84003623 Couch-Artrip House — status unmatched, held: no defensible footprint: nearest candidate 9.2m score 30.8
- 85001465 Point Pleasant Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88002669 Eastham House — status unmatched, held: no candidate footprint within 300m of NRHP point
- 92000897 Elm Grove — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97000784 Gold Houses, The — status unmatched, held: no defensible footprint: nearest candidate 17.3m score 22.7
