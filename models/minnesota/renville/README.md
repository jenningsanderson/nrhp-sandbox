# Renville County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-renville-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 9 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 6
- Index counts: `{"entries": 9, "finished": 0, "held": 3, "queued": 0, "unmatched": 6, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000842](01000842/README.md) | Heins Block | Olivia | `6016477c-e2e3-4f70-9299-a4c08f19a784` | held | HELD | 3.2 |
| [100006437](100006437/README.md) | Tinnes-Baker House | Bird Island | `7ca6d8c7-ee10-4f11-8b6c-bc7eb114353a` | held | HELD | 3.2 |
| [86001921](86001921/README.md) | Minneapolis and St. Louis Depot | Fairfax | `861b1abf-e7ba-4ca3-8c09-bfda6727723e` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

- 14000869 Sacred Heart Public School — status unmatched, held: no defensible footprint: nearest candidate 140.2m score 0.0
- 16000279 Hotel Sacred Heart — status unmatched, held: no defensible footprint: nearest candidate 16.7m score 23.3
- 73000995 Birch Coulee — status unmatched, held: site: tier S, never forced into a building footprint
- 86001281 Renville County Courthouse and Jail — status unmatched, held: no defensible footprint: nearest candidate 142.4m score 0.0
- 86001924 Rudi, Lars, House — status unmatched, held: no defensible footprint: nearest candidate 67.9m score 0.0
- 86002838 Brown, Joseph, House Ruins — status unmatched, held: site: tier S, never forced into a building footprint
