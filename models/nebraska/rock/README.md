# Rock County, Nebraska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `nebraska-rock-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 4, "finished": 2, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [06000640](06000640/README.md) | Bassett Lodge and Range Cafe | Bassett | `fb0a8007-6e97-4652-bdad-d186e3c2b21a` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
| [100011613](100011613/README.md) | Ash Creek Ranch Barn | Newport | `1d67ec8d-a038-453e-ab06-de95b960359b` | held | HELD | [{'label': 'Final', 'scores': '4/2/2/2/5 = 3.00'}] |
| [90000968](90000968/README.md) | Rock County Courthouse | Bassett | `9242492d-fc4c-4a15-ba94-c736e00a2de5` | finished | PASS | 3.8 |

## Census refs without a sculpt script yet

- 92000722 Carns State Aid Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
