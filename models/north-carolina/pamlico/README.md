# Pamlico County, North-Carolina — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-carolina-pamlico-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census refs: 2 · index entries: 2 · sculpt scripts: 1 · canonical packaged scripts/models: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 2, "finished": 1, "held": 0, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100009232](100009232/README.md) | Holt's Chapel School | Oriental | `7ea80d70-8dea-4a47-ac56-6acf853b6e0a` | finished | PASS | 3.9 |

## Census refs without a sculpt script yet

- 73001364 China Grove — status unmatched, held: no candidate footprint within 300m of NRHP point
