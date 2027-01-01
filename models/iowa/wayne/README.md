# Wayne County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-wayne-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 4, "finished": 0, "held": 3, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100004426](100004426/README.md) | Hotel Rea | Corydon | `b04dbb22-c65a-4a28-a17d-7bec71cb91c3` | held | HELD | 3.2 |
| [79000947](79000947/README.md) | Tedford, W. H., House | Corydon | `69807a95-9ba8-453f-8dcd-c9716d31ec15` | held | HELD | 3.1 |
| [86003189](86003189/README.md) | Nelson Round Barn | Allerton | `411cfffe-6b07-4988-be10-361a38b01957` | held | HELD | 2.8 |

## Census refs without a sculpt script yet

- 75000701 Pleasant Hill School — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
