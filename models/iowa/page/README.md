# Page County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-page-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 9 · sculpt scripts: 7 · packages built: 7 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 9, "finished": 2, "held": 5, "queued": 0, "unmatched": 2, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [08001382](08001382/README.md) | Iowan's Hotel | Essex | `d1c83303-fafb-4380-8459-6b55a7edf9fb` | held | HELD | 3.2 |
| [13001078](13001078/README.md) | Clarinda Carnegie Library | Clarinda | `f811b27d-f0a5-4200-8b39-8fd4267ce9d8` | held | HELD | 3.2 |
| [73000736](73000736/README.md) | Hepburn, Col. William Peters, House | Clarinda | `7ae94b3a-d8af-48ee-9cfd-4d4b523ccd0a` | finished | PASS | 3.5 |
| [81000262](81000262/README.md) | Page County Courthouse | Clarinda | `8db2765c-e57f-4108-8b8b-b11c596c33ff` | finished | PASS | 3.5 |
| [86001469](86001469/README.md) | McCoy Polygonal Barn | Hepburn vicinity | `34958209-9e20-475c-9ef7-4d9d1f1b1028` | held | HELD | 3.1 |
| [90001298](90001298/README.md) | Wabash Combination Depot--Shenandoah | Shenandoah | `9569a333-6a82-4b66-9eb6-c99cfd35b4b5` | held | HELD | 3.0 |
| [93001544](93001544/README.md) | White, W. T. S., House and Carriage House | Clarinda | `b54427af-f341-4c11-929a-af38dc576eda` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

- 75000697 Goldenrod Schoolhouse — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 84001293 Women's Christian Temperance Union Public Fountain — status unmatched, held: object: census only
