# Buena Vista County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-buena_vista-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 10 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 10, "finished": 1, "held": 5, "queued": 0, "unmatched": 4, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100012735](100012735/README.md) | Lewis “Lew” J. Metcalf Residence | Storm Lake | `c2d0a313-b022-4003-af5d-34114d49b622` | held | HELD | 2.5 |
| [11000814](11000814/README.md) | Danish Lutheran Church | Alta | `e3ce5a72-4cf3-4ff9-96f7-3fac0c1d6329` | held | HELD | 3.1 |
| [12000030](12000030/README.md) | Sioux Theatre | Sioux Rapids | `e2867860-91b6-47dd-9786-5f6234d7dda8` | held | HELD | 3.1 |
| [90001300](90001300/README.md) | Illinois Central Passenger Depot--Storm Lake | Storm Lake | `315978ce-cfcf-47a4-b0e9-9f0c6a052175` | held | HELD | 2.3 |
| [90001855](90001855/README.md) | Harker House | Storm Lake | `259260db-affd-4b4a-91b8-df60f394f9ca` | finished | PASS | 3.5 |
| [92000271](92000271/README.md) | Allee, Jesse J. and Mary F., House | Newell | `0e2d9f64-876f-4bdc-abec-0d500fc4099f` | held | HELD | 2.8 |

## Census refs without a sculpt script yet

- 100000485 Storm Lake High School — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 76000737 Chicago, Milwaukee and Pacific Railroad-Albert City Station — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 83000346 Storm Lake Public Library — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 98000754 Brooke Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
