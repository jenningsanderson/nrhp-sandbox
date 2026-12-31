# Mahnomen County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-mahnomen-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 3, "finished": 0, "held": 0, "queued": 2, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 84001488 Mahnomen County Courthouse — status queued, held: matched candidate score 35.8 dist 4.2m area 1064.5m2; sculpt in progress this run
- 88003011 Mahnomen City Hall — status queued, held: matched candidate score 36.1 dist 3.9m area 297.9m2; sculpt in progress this run
- 89000077 Mahnomen County Fairgrounds Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
