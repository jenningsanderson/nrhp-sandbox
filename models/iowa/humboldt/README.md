# Humboldt County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-humboldt-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 7, "finished": 0, "held": 3, "queued": 0, "unmatched": 4, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02001601](02001601/README.md) | Taft, Stephen Harris, House | Humboldt | `fcbb526f-5b93-4aea-b211-9fd6b5954092` | held | HELD | 3.1 |
| [03000823](03000823/README.md) | Humboldt County Court House | Dakota City | `2977b826-ca39-41e5-9009-f5912b7d3b7a` | held | HELD | 3.1 |
| [83000368](83000368/README.md) | Humboldt Free Public Library | Humboldt | `f024bcfd-80bd-408c-a4ee-8ee6fa8cb635` | held | HELD | 3.1 |

## Census refs without a sculpt script yet

- 78001223 Brown, Corydon, House — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 95000099 Renwick Generating Plant — status unmatched, held: district: census only, contributing buildings not individually matched this run
- 98000522 Des Moines River Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 98000523 Berkhimer Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
