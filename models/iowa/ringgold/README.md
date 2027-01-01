# Ringgold County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-ringgold-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 6, "finished": 0, "held": 4, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [79000939](79000939/README.md) | Ringgold County Jail | Mount Ayr | `e965ae87-cade-41b3-acd2-0bfb112e67fa` | held | HELD | 3.1 |
| [81000267](81000267/README.md) | Ringgold County Courthouse | Mount Ayr | `1581c828-1574-4971-af5a-be126d8d969d` | held | HELD | 3.0 |
| [86003172](86003172/README.md) | Shay, Lee, Farmhouse | Maloy | `007dec77-530e-4326-a2ac-d6b00b496490` | held | HELD | 3.2 |
| [90001801](90001801/README.md) | Middlefork Methodist Episcopal Church | Redding | `8841e704-52f8-414f-b50a-a074641a8d8f` | held | HELD | 3.5 |

## Census refs without a sculpt script yet

- 07000451 Beaconsfield Supply Store — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 86001471 Buck, W. J., Polygonal Barn — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
