# McKenzie County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-mckenzie-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 3, "finished": 0, "held": 1, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [80002919](80002919/README.md) | Grassy Butte Post Office | Grassy Butte | `3e5e1fee-b989-4c78-929d-558788675e49` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 08000278 Sandstone School — status unmatched, held: no defensible footprint: nearest candidate 209.5m/34.4m2 score 0, next cluster 243m+; documented sandstone school+entry tower not in Overture near NRHP point
- 97000239 Fairview Lift Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
