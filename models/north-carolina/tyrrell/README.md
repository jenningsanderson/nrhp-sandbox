# Tyrrell County, North-Carolina — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-carolina-tyrrell-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census refs: 3 · index entries: 3 · sculpt scripts: 1 · canonical packaged scripts/models: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 3, "finished": 1, "held": 0, "queued": 0, "unmatched": 2, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [79001756](79001756/README.md) | Tyrrell County Courthouse | Columbia | `df1e8969-9415-4424-a6c1-c1f5ab6ac0ed` | finished | PASS | 3.7 |

## Census refs without a sculpt script yet

- 92000078 Scuppernong River Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 94000219 Columbia Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
