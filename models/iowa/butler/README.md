# Butler County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-butler-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 7, "finished": 2, "held": 2, "queued": 0, "unmatched": 3, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [07000347](07000347/README.md) | Netcott--Pfeiffer House | Parkersburg | `895277c5-70c9-4550-b7b2-1b81e2d7b2a9` | held | HELD | 3.0 |
| [10001205](10001205/README.md) | McBride, Charles H. & Theresa H., Bungalow | Shell Rock | `086f542e-d452-42ed-bf7d-8c7da7f9138e` | held | HELD | 3.4 |
| [79000883](79000883/README.md) | Coldwater Church of the Brethren | Greene | `53309c19-9c88-4163-badb-8bff0d868a13` | finished | PASS | 3.5 |
| [79000884](79000884/README.md) | Wolf, Charles, House | Parkersburg | `0bdab687-7433-4734-8504-128d7f094618` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 13001075 Renken, Renke and Wubke, House — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 98000753 Cherry Street Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 99000307 Shell Rock Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
