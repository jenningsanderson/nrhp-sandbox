# Summers County, West Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-summers-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 9 · sculpt scripts: 0 · census refs without sculpt: 9
- Index counts: `{"entries": 9, "finished": 0, "held": 0, "queued": 1, "unmatched": 8, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 01000775 Cooper's Mill — status unmatched, held: no defensible footprint: nearest candidate 113.6m score 0.0
- 05000661 Hinton Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100006824 Hilltop Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 76001946 Graham, Col. James, House — status unmatched, held: no defensible footprint: nearest candidate 9.1m score 30.9
- 80004042 Jordan's Chapel — status unmatched, held: no defensible footprint: nearest candidate 299.0m score 0.0
- 81000608 Summers County Courthouse — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 84003670 Hinton Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85000404 Pence Springs Hotel Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88002956 Gwinn, Samuel, Plantation — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
