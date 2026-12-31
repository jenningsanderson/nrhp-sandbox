# Pennington County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-pennington-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 4, "finished": 0, "held": 0, "queued": 3, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 100005247 Thief River Falls Auditorium and Municipal Building — status queued, held: matched candidate score 109.6 dist 0.0m area 1026.1m2; sculpt in progress this run
- 83003763 Thief River Falls Public Library — status queued, held: matched candidate score 110.5 dist 0.0m area 256.5m2; sculpt in progress this run
- 90002202 Red River Trail:  Goose Lake Swamp Section — status unmatched, held: site: tier S, never forced into a building footprint
- 95000852 Minneapolis St. Paul and Sault Ste. Marie Depot — status queued, held: matched candidate score 90.0 dist 0.0m area 771.4m2; sculpt in progress this run
