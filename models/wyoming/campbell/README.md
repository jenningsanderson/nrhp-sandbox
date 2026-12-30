# Campbell County, Wyoming — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `wyoming-campbell-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 5, "finished": 3, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [08001002](08001002/README.md) | Gillette Post Office | Gillette | `c1ff7104-595c-4b58-9c43-38106a1af79f` | finished | PASS | 3.5 |
| [100004422](100004422/README.md) | Gillette City Hall (1936) | Gillette | `944738ce-4abe-453d-b5a2-52f36385935a` | finished | PASS | 3.6 |
| [100010677](100010677/README.md) | Campbell County State Experiment Farm, Exhibition Hall | Gillette | `9c56cffc-7397-44bf-a1e6-f7361035ea77` | held | HELD | 3.4 |
| [100012462](100012462/README.md) | Clinker Stone House | Weston | `383c2efc-ddbe-4857-9fad-c7d9aebd709e` | finished | PASS | 3.5 |

## Census refs without a sculpt script yet

- 100008517 Gillette Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
