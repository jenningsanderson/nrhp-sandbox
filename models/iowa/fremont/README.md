# Fremont County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-fremont-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 9 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 9, "finished": 0, "held": 5, "queued": 0, "unmatched": 4, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01001542](01001542/README.md) | Rector, Jason and Elizabeth Baylor, House | Thurman | `e4b2c636-aedf-4ec5-87cc-315b13d2f15f` | held | HELD | 2.8 |
| [75000689](75000689/README.md) | Todd House | Tabor | `987a8bf9-d154-4ce6-9f6c-f5dce79cd95a` | held | HELD | 2.8 |
| [81000238](81000238/README.md) | Fremont County Courthouse | Sidney | `b4a7e972-4965-47fc-bd56-2bd0fcd99d3d` | held | HELD | 3.0 |
| [83000359](83000359/README.md) | Hamburg Public Library | Hamburg | `a713ca13-64d0-4739-9915-7beba2609d97` | held | HELD | 3.4 |
| [83000360](83000360/README.md) | St. Patrick Church | Imogene | `5218e1bc-1816-422c-9665-5b20c7be3fd5` | held | HELD | 3.1 |

## Census refs without a sculpt script yet

- 06001220 Hunter School — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 07001117 Tabor Antislavery Historic District — status unmatched, held: district: census only, contributing buildings not individually matched this run
- 11000720 Tabor Congregational Church — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 76000773 Chautauqua Pavilion — status unmatched, held: structure: tier S, never forced into a building footprint
