# Lake Of The Woods County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-lake_of_the_woods-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 3, "finished": 0, "held": 0, "queued": 1, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 05000809 Canadian National Railways Depot — status queued, held: matched candidate score 19.3 dist 20.7m area 427.1m2; sculpt in progress this run
- 73000982 Northwest Point — status unmatched, held: site: tier S, never forced into a building footprint
- 94001080 Norris Camp — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
