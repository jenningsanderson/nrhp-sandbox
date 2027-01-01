# Pierce County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-pierce-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 3, "finished": 0, "held": 2, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000070](00000070/README.md) | Blackshear Depot | Blackshear | `45795ff6-5d7d-4504-910a-f95a82275201` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/2 = 3.00'}] |
| [80001220](80001220/README.md) | Pierce County Courthouse | Blackshear | `71c59078-9695-42e0-b6fd-b7915e2e5b9e` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/2 = 3.00'}] |

## Census refs without a sculpt script yet

- 80001221 Pierce County Jail — status unmatched, held: no defensible footprint: nearest 30.3 score 467m2 named Blackshear City Hall vs 89m2 jail; merged/repurposed complex, rematch needed
