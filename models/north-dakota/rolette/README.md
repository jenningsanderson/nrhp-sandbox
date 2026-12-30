# Rolette County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-rolette-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 3, "finished": 1, "held": 0, "queued": 0, "unmatched": 2, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [14000588](14000588/README.md) | U.S. Inspection Station--St. John, North Dakota | St. John | `906913ef-1745-487f-a744-49516e01ecf7` | finished | PASS | 3.9 |

## Census refs without a sculpt script yet

- 08000681 Coghlan Castle — status unmatched, held: no defensible footprint: castle absent from Overture 2026-12-16.0 near NRHP point; nearest buildings 155m+ south are the farm operation described 1/8mi south in nomination (24.4x12.5m L-shaped, rejected on size/form); queued for rematch if footprint appears
- 86002755 Cote, Urbain, Round Barn — status unmatched, held: no defensible footprint: NRHP point lat 47.644 is ~1 degree south of Dunseith (legal Sec.1 T161N R73W, 0.5mi S/E of Dunseith); no round/winged footprint found in Overture near corrected vicinity; barn extant per 2025-26 restoration reports; queued for rematch with verified coordinates
