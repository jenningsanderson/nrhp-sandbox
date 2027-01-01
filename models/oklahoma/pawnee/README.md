# Pawnee County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-pawnee-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 13 · sculpt scripts: 6 · census refs without sculpt: 7
- Index counts: `{"entries": 13, "finished": 2, "held": 4, "queued": 0, "unmatched": 7, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [73001567](73001567/README.md) | Pawnee Indian Agency | Pawnee | `None` | held | HELD | 2.7 |
| [84003398](84003398/README.md) | Blackburn Methodist Church | Blackburn | `None` | finished | PASS | 3.8 |
| [84003402](84003402/README.md) | Mullendore Mansion | Cleveland | `None` | held | HELD | 3.4 |
| [84003406](84003406/README.md) | Pawnee County Courthouse | Pawnee | `None` | held | HELD | 3.0 |
| [87001257](87001257/README.md) | Ralston Opera House | Ralston | `None` | held | HELD | 2.8 |
| [94000486](94000486/README.md) | Pawnee Armory | Pawnee | `None` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 00001577 Pawnee Agency and Boarding School Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 03000873 Pawnee Municipal Swimming Pool and Bathhouse — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 07000514 First State Bank of Maramec — status unmatched, held: no defensible footprint: nearest candidate 247.5m score 0.0
- 14000428 Blue Hawk Peak Ranch (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 75001571 Blue Hawk Peak Ranch — status unmatched, held: no candidate footprint within 300m of NRHP point
- 78002256 Arkansas Valley National Bank — status unmatched, held: no defensible footprint: nearest candidate 25.5m score 14.5
- 79002016 Corliss Steam Engine — status unmatched, held: structure: tier S, never forced into a building footprint
