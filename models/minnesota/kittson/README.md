# Kittson County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-kittson-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 4, "finished": 0, "held": 0, "queued": 1, "unmatched": 3, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 100012386 Teien Central School — status queued, held: matched candidate score 31.2 dist 8.8m area 117.9m2; sculpt in progress this run
- 14000257 U.S. Inspection Station-Noyes, Minnesota — status unmatched, held: no candidate footprint within 300m of NRHP point
- 84001480 St. Nicholas Orthodox Church — status unmatched, held: no candidate footprint within 300m of NRHP point
- 89001659 Lake Bronson State Park WPA/Rustic Style Historic Resources — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
