# Monroe County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-monroe-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 10 · sculpt scripts: 7 · packages built: 7 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 10, "finished": 0, "held": 7, "queued": 0, "unmatched": 3, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [81000258](81000258/README.md) | Monroe County Courthouse | Albia | `8e76dc46-1648-43e0-8fa3-5516f2d91c1a` | held | HELD | 2.8 |
| [83000393](83000393/README.md) | Perry, T. B., House | Albia | `19859fd7-4382-47c6-826a-6ea728983457` | held | HELD | 2.78 |
| [84001289](84001289/README.md) | Noble-Kendall House | Albia | `6c3ebbe8-2d1e-4297-9472-5ccd96e80573` | held | HELD | 3.2 |
| [85001379](85001379/README.md) | Elbert-Bates House | Albia | `4b400914-daae-4397-bb9b-a4e85a06da77` | held | HELD | 3.36 |
| [86001465](86001465/README.md) | Clark Round Barn | Tyrone | `e4b159c5-579e-456f-b6cc-c59e6f1ee407` | held | HELD | 3.22 |
| [87000027](87000027/README.md) | Jenkins, Dr. George A., House | Albia | `65742165-2f93-4f9b-8454-4cbc69b5a3df` | held | HELD | 3.14 |
| [94001100](94001100/README.md) | White, Arvine and Elizabeth W., House | Albia | `8c866a89-4737-4947-a942-f130524f8b93` | held | HELD | 3.42 |

## Census refs without a sculpt script yet

- 85000007 Albia Square and Central Commercial Historic District — status unmatched, held: district: census only, contributing buildings not individually matched this run
- 92000426 Saint Patrick's Roman Catholic Church — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 94000351 Brick Gothic House — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
