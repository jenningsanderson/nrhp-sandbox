# Marshall County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-marshall-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 5, "finished": 2, "held": 2, "queued": 0, "unmatched": 1, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [09000216](09000216/README.md) | United States Post Office Madill | Madill | `441552c9-17f2-410c-9814-c54bc25440b6` | held | PASS | 3.8 |
| [16000373](16000373/README.md) | Oakland School | Oakland | `e2371017-0ef9-4498-9f63-27bee9016a17` | finished | PASS | 3.8 |
| [84003154](84003154/README.md) | Marshall County Courthouse | Madill | `9d1885db-64b9-44c2-bbba-eef5f7a898a8` | finished | PASS | 4.0 |
| [85000846](85000846/README.md) | Worth Hotel | Madill | `d90d6367-c734-4ee9-8062-af254892c85e` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/4/2 = 3.20'}] |

## Census refs without a sculpt script yet

- 13000941 Bounds, James H., Barn — status unmatched, held: no defensible footprint: nearest candidate 190.3m score 0.0
