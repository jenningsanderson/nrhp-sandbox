# Raleigh County, West Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-raleigh-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 10 · sculpt scripts: 0 · census refs without sculpt: 10
- Index counts: `{"entries": 10, "finished": 0, "held": 0, "queued": 2, "unmatched": 8, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 00001309 Beckley Feed and Hardware Company — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 06000163 Sophia Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100000947 Beckley Mill Site — status unmatched, held: site: tier S, never forced into a building footprint
- 100008836 New Salem Baptist Church — status unmatched, held: no defensible footprint: nearest candidate 252.0m score 0.0
- 100010187 Wright-Hunter Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 70000665 Wildwood — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 84003658 St. Colman's Roman Catholic Church and Cemetery — status unmatched, held: no defensible footprint: nearest candidate 402.3m score 0.0
- 90001640 Trump--Lilly Farmstead — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94000722 Beckley Courthouse Square Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 98000287 Little Beaver Dam — status unmatched, held: structure: tier S, never forced into a building footprint
