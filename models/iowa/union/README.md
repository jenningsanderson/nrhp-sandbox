# Union County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-union-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 6, "finished": 1, "held": 3, "queued": 0, "unmatched": 2, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02001223](02001223/README.md) | Jefferson Elementary School | Creston | `9a44313d-0981-4796-ba30-5ef61bf9ea0b` | held | HELD | 3.4 |
| [09000298](09000298/README.md) | Iowana Hotel | Creston | `9ce6c552-d844-4285-8e4c-4c4dd37fb928` | held | HELD | 3.1 |
| [73000739](73000739/README.md) | Chicago, Burlington and Quincy Railroad-Creston Station | Creston | `6bbdf839-b864-4007-9f77-7a0d24ed7c3e` | finished | PASS | 3.6 |
| [78001264](78001264/README.md) | U. S. Post Office | Creston | `12d69bf3-f70b-4bcb-b6fa-23e5343494f7` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 13001079 Odd Fellows Block — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 98000479 Grand River Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
