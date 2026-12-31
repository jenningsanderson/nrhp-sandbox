# Palo Alto County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-palo_alto-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 4, "finished": 0, "held": 2, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [77000545](77000545/README.md) | Ormsby-Kelly House | Emmetsburg | `98587d09-acaa-4d8d-bc90-e3658930e16a` | held | HELD | 3.1 |
| [83000397](83000397/README.md) | Emmetsburg Public Library | Emmetsburg | `9d1cbd60-e41c-4513-b7c2-50b88d130813` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 00001679 Grotto of the Redemption — status unmatched, held: structure: tier S, never forced into a building footprint
- 10000276 First Presbyterian Church — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
