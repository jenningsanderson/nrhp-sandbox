# Cottonwood County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-cottonwood-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 4, "finished": 0, "held": 0, "queued": 3, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 70000291 Jeffers Petroglyphs Site — status unmatched, held: site: tier S, never forced into a building footprint
- 77000728 Cottonwood County Courthouse — status queued, held: matched candidate score 90.0 dist 0.0m area 630.5m2; sculpt in progress this run
- 86001285 Bargen, Isaac, House — status queued, held: matched candidate score 39.2 dist 0.8m area 154.2m2; sculpt in progress this run
- 86001286 Chicago, St. Paul, Minneapolis, and Omaha Depot — status queued, held: matched candidate score 90.0 dist 0.0m area 1249.0m2; sculpt in progress this run
