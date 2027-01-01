# Worth County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-worth-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 6, "finished": 1, "held": 2, "queued": 0, "unmatched": 3, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000985](00000985/README.md) | First Methodist Episcopal Church | Kensett | `99a3bf46-94b4-4793-a373-afb2e0a3c89a` | finished | PASS | 3.9 |
| [81000276](81000276/README.md) | Old Worth County Courthouse | Northwood | `f79df8c0-0b4d-4335-9ffa-01c6c53aa80a` | held | HELD | 3.0 |
| [81000705](81000705/README.md) | Worth County Courthouse | Northwood | `91815702-14f3-4271-8682-220e164d7c8e` | held | HELD | 3.0 |

## Census refs without a sculpt script yet

- 06000857 Northwood Central Avenue Historic District — status unmatched, held: district: census only, contributing buildings not individually matched this run
- 76000815 Chicago, Milwaukee, and St. Paul Railroad-Grafton Station — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 78001274 Rhodes Mill — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
