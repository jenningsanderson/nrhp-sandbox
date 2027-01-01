# Latimer County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-latimer-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 20 · sculpt scripts: 6 · census refs without sculpt: 14
- Index counts: `{"entries": 20, "finished": 1, "held": 5, "queued": 0, "unmatched": 14, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [80003271](80003271/README.md) | Rosenstein Building | Wilburton | `ce595d1b-1eb1-4666-8d47-a16bb4c00d3c` | held | HELD | 2.7 |
| [80003272](80003272/README.md) | Sacred Heart Catholic Church and Rectory | Wilburton | `b68fcd55-24f2-4927-b65d-837e9f48b13c` | held | HELD | 3.2 |
| [80003273](80003273/README.md) | Cupco Church | Yanush | `6a8687fa-91d9-434b-92db-91ae9f218423` | held | HELD | 2.8 |
| [88001392](88001392/README.md) | Ash Creek School | Wilburton | `c5cf6b63-1190-44ee-81cc-59a3c8edac1d` | finished | PASS | 3.5 |
| [88001394](88001394/README.md) | Cambria School | Hartshorne | `2118d600-14cd-4592-bdbf-f56479c79c1f` | held | HELD | 2.9 |
| [88001397](88001397/README.md) | Panola High School and Gymnasium | Panola | `5b09af08-afa2-405d-9d86-6ef07df94638` | held | HELD | 3.3 |

## Census refs without a sculpt script yet

- 10000626 Administration Building — status unmatched, held: no defensible footprint: nearest candidate 38.5m score 1.5
- 100007234 Edwards-Hardaway Homestead and Cemetery — status unmatched, held: no defensible footprint: nearest candidate 22.5m score 47.5
- 10001008 Eastern Oklahoma Tuberculosis Sanatorium — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 72001068 Pusley's Station — status unmatched, held: site: tier S, never forced into a building footprint
- 72001069 Edwards Store — status unmatched, held: no defensible footprint: nearest candidate 174.7m score 0.0
- 72001070 Holloway's Station — status unmatched, held: site: tier S, never forced into a building footprint
- 72001072 Riddle's Station Site — status unmatched, held: site: tier S, never forced into a building footprint
- 80003268 Great Western Coal and Coke Company Building — status unmatched, held: no defensible footprint: nearest candidate 23.9m score 16.1
- 80003269 Great Western Coal and Coke Company Mine No. 3 — status unmatched, held: site: tier S, never forced into a building footprint
- 80003270 Mitchell Hall — status unmatched, held: no defensible footprint: nearest candidate 241.4m score 0.0
- 88001393 Bowers School — status unmatched, held: no defensible footprint: nearest candidate 249.5m score 0.0
- 88001395 Colony Park Pavilion — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001396 Degnan School — status unmatched, held: no candidate footprint within 300m of NRHP point
- 96000489 Robbers Cave State Park — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
