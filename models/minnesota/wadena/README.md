# Wadena County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-wadena-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 4, "finished": 0, "held": 0, "queued": 3, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 88003010 Commercial Hotel — status queued, held: matched candidate score 90.0 dist 0.0m area 562.0m2; sculpt in progress this run
- 88003012 Northern Pacific Passenger Depot — status queued, held: matched candidate score 34.9 dist 5.1m area 390.0m2; sculpt in progress this run
- 88003227 Peterson-Biddick Seed and Feed Company — status unmatched, held: no defensible footprint: nearest candidate 168.7m score 0.0
- 88003228 Wadena Fire and City Hall — status queued, held: matched candidate score 90.0 dist 0.0m area 1096.3m2; sculpt in progress this run
