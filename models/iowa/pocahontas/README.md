# Pocahontas County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-pocahontas-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 3, "finished": 1, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [81000264](81000264/README.md) | Pocahontas County Courthouse | Pocahontas | `78724da5-2887-4d09-89be-f4b538cb9151` | finished | PASS | 3.5 |
| [94000086](94000086/README.md) | Saints Peter and Paul Catholic Church | Pocahontas | `8d0a9f12-4abd-4d1b-8bd5-7826ae1b7b9a` | held | HELD | 3.7 |

## Census refs without a sculpt script yet

- 74000804 Laurens Carnegie Free Library — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
