# Jackson County, West Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-jackson-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 11 · sculpt scripts: 0 · census refs without sculpt: 11
- Index counts: `{"entries": 11, "finished": 0, "held": 0, "queued": 4, "unmatched": 7, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 04000919 Ripley Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 05001007 Faber Double--Crib Barn — status unmatched, held: no defensible footprint: nearest candidate 31.1m score 8.9
- 07000243 Ravenswood "Old Town" Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100012517 Hutchinson-Parsons-Fulk Mail Pouch Barn — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 79002582 Staats Mill Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 80004023 Armstrong House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 81000602 Sarvis Fork Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 85001551 Rankin Octagonal Barn — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 85003409 Lemley--Wood--Sayer House — status unmatched, held: no defensible footprint: nearest candidate 14.1m score 25.9
- 92001482 Clerc--Carson House — status unmatched, held: no defensible footprint: nearest candidate 423.6m score 0.0
- 98000286 Otterbein Church — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
