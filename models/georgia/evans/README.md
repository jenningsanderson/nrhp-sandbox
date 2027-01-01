# Evans County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-evans-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 4, "finished": 0, "held": 3, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [80001018](80001018/README.md) | Evans County Courthouse | Claxton | `37df87c7-1519-475c-bbaa-07830e1449b5` | held | HELD | [{'label': 'Final', 'scores': '3/3/3.5/3/3 = 3.1'}] |
| [82002412](82002412/README.md) | DeLoach, George W., House | Hagan | `a0715997-b94a-48c4-bcd3-595af27e1015` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3/3/3.5 = 3.2'}] |
| [83000192](83000192/README.md) | Daniel, Dr. James W., House | Claxton | `c019d288-694a-4811-86b5-1b9652ab39fd` | held | HELD | [{'label': 'Final', 'scores': '3/2.5/3/3/2.5 = 2.8'}] |

## Census refs without a sculpt script yet

- 80001019 Green, Mitchell J., Plantation — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
