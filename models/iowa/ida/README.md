# Ida County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-ida-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 5, "finished": 1, "held": 3, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [74000787](74000787/README.md) | Ida County Courthouse | Ida Grove | `c4a08efb-c462-49eb-958c-ac25241f29d1` | held | HELD | 3.3 |
| [74000788](74000788/README.md) | Moorehead Stagecoach Inn | Ida Grove | `b296d762-3a0b-4ead-9ac6-cd46c657308e` | held | HELD | 3.1 |
| [86001438](86001438/README.md) | Waveland Round Barn | Cushing | `aeda8320-7c4a-45ec-b1ce-9561c4526e1f` | held | HELD | 3.0 |
| [88001945](88001945/README.md) | Warnock, Dr. Francis B., House | Battle Creek | `de808470-e0a0-4c7b-84e3-f1aaf3cb6acb` | finished | PASS | 3.5 |

## Census refs without a sculpt script yet

- 83000369 Bell, Alvin Bushnell, House — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
