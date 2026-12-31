# Yalobusha County, Mississippi — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `mississippi-yalobusha-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 3 · census refs without sculpt: 1
- Index counts: `{"entries": 4, "finished": 1, "held": 2, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100005035](100005035/README.md) | Simmons House | Water Valley | `592077e5-35f7-402b-9162-e02d45530a0e` | finished | PASS | 3.6 |
| [100011484](100011484/README.md) | Walker High School | Oakland | `a3cc338b-ac1b-482b-958e-9f1e9e67c902` | held | HELD | 1.6 |
| [85000845](85000845/README.md) | US Post Office--Water Valley | Water Valley | `894a9221-4e55-4e8f-9ab8-31f4095c607f` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 12000158 Water Valley Main Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
