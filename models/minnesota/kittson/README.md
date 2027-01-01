# Kittson County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-kittson-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 4, "finished": 0, "held": 1, "queued": 0, "unmatched": 3, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100012386](100012386/README.md) | Teien Central School | Teien Township | `e2531191-e96e-4dd5-85ee-3c3e9f60c6a3` | held | HELD | 3.3 |

## Census refs without a sculpt script yet

- 14000257 U.S. Inspection Station-Noyes, Minnesota — status unmatched, held: no candidate footprint within 300m of NRHP point
- 84001480 St. Nicholas Orthodox Church — status unmatched, held: no candidate footprint within 300m of NRHP point
- 89001659 Lake Bronson State Park WPA/Rustic Style Historic Resources — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
