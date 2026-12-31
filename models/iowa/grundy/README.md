# Grundy County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-grundy-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 0
- Index counts: `{"entries": 3, "finished": 1, "held": 2, "queued": 0, "unmatched": 0, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100005565](100005565/README.md) | Grundy Center High School | Grundy Center | `e54d7de4-6e26-4c51-b641-4a4636f07cca` | held | HELD | 3.3 |
| [81000239](81000239/README.md) | Grundy County Courthouse | Grundy Center | `c778a680-ab89-41d9-a487-d4a88425ee37` | held | HELD | 3.2 |
| [84001253](84001253/README.md) | Chris Neessen House | Wellsburg | `fd836488-52db-4147-823e-0dc692d95ba2` | finished | PASS | 3.5 |
