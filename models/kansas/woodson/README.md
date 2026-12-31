# Woodson County, Kansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `kansas-woodson-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 4, "finished": 2, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [85002951](85002951/README.md) | Woodson County Courthouse | Yates Center | `956496eb-2cfc-40c7-8f95-ecc7e949d5b1` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.5'}] |
| [85003146](85003146/README.md) | Stockbrands and Kemmerer Department Store | Yates Center | `030c6725-cc92-4dd9-ab09-d807407e92f1` | finished | PASS | 3.5 |
| [87000974](87000974/README.md) | Yates Center Carnegie Library | Yates Center | `e6e3ad1e-dfdd-44e9-80c4-26bb0a965b32` | held | HELD | [{'label': 'Final', 'scores': '3.5/4/3.5/4/2 = 3.4'}] |

## Census refs without a sculpt script yet

- 86001120 Yates Center Courthouse Square Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
