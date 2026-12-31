# Chickasaw County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-chickasaw-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 4, "finished": 0, "held": 2, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [79000889](79000889/README.md) | John Foley House | New Hampton | `1b252152-1774-400b-ba03-004021681f13` | held | HELD | 3.1 |
| [86001421](86001421/README.md) | George Darrow Round Barn | Alta Vista vic. | `890654d2-7d33-4fb3-a515-501306fb835a` | held | HELD | 2.8 |

## Census refs without a sculpt script yet

- 79000888 Chickasaw Octagon House — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 81000228 Chickasaw County Courthouse — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
