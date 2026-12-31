# Jefferson County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-jefferson-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 6, "finished": 2, "held": 2, "queued": 0, "unmatched": 2, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100003924](100003924/README.md) | Ririe Community Hall | Ririe | `e55a004c-9da5-4dd6-b568-7a105fb80a13` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/3 = 3.20'}, {'label': 'Final', 'scores': '4/3/3/3/3 = 3.20'}] |
| [78001068](78001068/README.md) | Hotel Patrie | Roberts | `c0c31084-163e-4f28-9d01-354fd29396d8` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
| [82000387](82000387/README.md) | Scott, Josiah, House | Annis | `2eb5742e-bb2a-4507-b216-42fe3b4c8fd2` | finished | PASS | 3.6 |
| [87001586](87001586/README.md) | Jefferson County Courthouse | Rigby | `eb2e541d-7bb9-4db2-a27a-711e32ec5874` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Final', 'scores': '3/4/3/3/3 = 3.20'}] |

## Census refs without a sculpt script yet

- 97000759 Ririe A Pegram Truss Railroad Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 97000760 Ririe B Pegram Truss Railroad Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
