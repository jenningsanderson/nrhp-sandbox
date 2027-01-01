# Davis County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-davis-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 12 · sculpt scripts: 7 · packages built: 7 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 12, "finished": 2, "held": 5, "queued": 0, "unmatched": 5, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [04000514](04000514/README.md) | West Grove United Methodist Church | West Grove | `08b5826c-ac2e-4d20-8a63-c7a33165da46` | finished | PASS | 3.7 |
| [04001350](04001350/README.md) | Wishard, Henry, House | Bloomfield | `2e7bee93-cce3-443d-a7c4-fa759266dc24` | held | HELD | 3.4 |
| [15000721](15000721/README.md) | Bloomfield Public Library | Bloomfield | `c83f1b26-f885-494e-bd7a-ed717ef2f95d` | held | HELD | 3.3 |
| [75000680](75000680/README.md) | Weaver, James B., House | Bloomfield | `9260f536-69ec-461f-906f-59674ce5ce03` | finished | PASS | 3.6 |
| [76000758](76000758/README.md) | Troy Academy | Troy | `eac9654a-6b49-4753-98a9-fc60ea9c6437` | held | HELD | 3.4 |
| [78001213](78001213/README.md) | Findley, William, House | Bloomfield | `f525558a-43cb-4f5f-95d4-8d028ba36513` | held | HELD | 3.2 |
| [82000404](82000404/README.md) | Wilson, Asa, House | Bloomfield | `c8472bc2-91b2-4ce2-8164-0adcc2b28933` | held | HELD | 3.3 |

## Census refs without a sculpt script yet

- 03000125 Trimble--Parker Historic Farmstead District — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 09000826 "Lockkeeper's" House — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 74000779 Davis County Courthouse — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 74000780 Stringtown House — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 76000756 Bloomfield Square — status unmatched, held: district: census only, contributing buildings not individually matched this run
