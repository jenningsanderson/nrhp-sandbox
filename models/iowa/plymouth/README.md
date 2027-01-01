# Plymouth County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-plymouth-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 11 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 11, "finished": 2, "held": 4, "queued": 0, "unmatched": 5, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [09001303](09001303/README.md) | Sacred Heart Hospital | LeMars | `f1aa0bf9-4157-49b3-b3fc-d1c317c6fa1f` | held | HELD | 2.9 |
| [12000403](12000403/README.md) | Akron Opera House | Akron | `73a571bc-d4e9-4c68-b424-eadc414db28c` | held | HELD | 3.1 |
| [76000797](76000797/README.md) | St. George's Episcopal Church | Le Mars | `3271eac8-6181-430e-8b29-a1bf589928aa` | finished | HELD | 3.5 |
| [79000922](79000922/README.md) | Le Mars Public Library | Le Mars | `cb3f4a5c-49d6-4c21-9f41-d57d423c404a` | held | HELD | 3.1 |
| [81000263](81000263/README.md) | Plymouth County Courthouse | Le Mars | `2e6f5f4d-d2ec-4399-a8e4-6c2ce940b88d` | finished | PASS | 3.6 |
| [99000492](99000492/README.md) | Le Mars Central High School | Le Mars | `bc72c277-4191-4e47-a0f0-e41f81c8edeb` | held | HELD | 3.3 |

## Census refs without a sculpt script yet

- 00001680 Reeves Farmstead Historic District — status unmatched, held: district: census only, contributing buildings not individually matched this run
- 01000858 Le Mars Municipal Park and Golf Course Historic District — status unmatched, held: district: census only, contributing buildings not individually matched this run
- 08000329 Foster Park Historic District — status unmatched, held: district: census only, contributing buildings not individually matched this run
- 12000908 Le Mars Downtown Commercial Historic District — status unmatched, held: district: census only, contributing buildings not individually matched this run
- 86003194 Tonsfeldt Round Barn — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
