# Howard County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-howard-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 8, "finished": 0, "held": 5, "queued": 0, "unmatched": 3, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [77000517](77000517/README.md) | Kellow House | Cresco | `5005ef32-9b83-4cf1-af08-23877b9277d9` | held | HELD | 3.2 |
| [81000246](81000246/README.md) | Howard County Courthouse | Cresco | `ee3e1eb4-ad62-4993-84f3-67119882fc81` | held | HELD | — |
| [82000408](82000408/README.md) | South Ward School | Cresco | `370b73e9-a212-412a-b2f5-da5eacc79007` | held | HELD | — |
| [86001437](86001437/README.md) | Polygonal Barn, New Oregon Township | Cresco | `306d6b1a-e951-4b11-a00a-97b1d0d21484` | held | HELD | — |
| [88002806](88002806/README.md) | Bohemian Savings Bank | Protivin | `c2e327bc-8cdc-4418-a412-f9053a3e54b1` | held | HELD | — |

## Census refs without a sculpt script yet

- 77000518 Lime Springs Mill Complex — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 81000245 Cresco Opera House — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 82002621 Fellows, James C., House — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
