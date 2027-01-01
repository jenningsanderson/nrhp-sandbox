# Sherburne County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-sherburne-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 0 · packages built: 0 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 5, "finished": 0, "held": 0, "queued": 0, "unmatched": 5, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 04000540 Elkhi Stadium — status unmatched, held: structure: tier S, never forced into a building footprint
- 12000284 Elk River Water Tower — status unmatched, held: structure: tier S, never forced into a building footprint
- 66000406 Kelley, Oliver H., Homestead — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80002175 Fox, Herbert M., House — status unmatched, held: building unmatched: zero Overture candidates in matches file; nomination cached cache-mn7
- 86001671 Minnesota State Reformatory for Men Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
