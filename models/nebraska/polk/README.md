# Polk County, Nebraska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `nebraska-polk-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 4, "finished": 2, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [77000835](77000835/README.md) | Mickey, Gov. John Hopwood, House | Osceola | `87f389dd-6db6-4098-841c-45593228674a` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/4/2 = 3.20'}] |
| [88000915](88000915/README.md) | Wilson, Victor E., House | Stromsburg | `722390db-8508-411e-b55c-e648ca3fd8a6` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/3/4 = 3.80'}] |
| [89002238](89002238/README.md) | Polk County Courthouse | Osceola | `a5e1161e-2372-41a8-971a-76e862d882f1` | finished | PASS | 3.8 |

## Census refs without a sculpt script yet

- 73001072 Morrill, Charles H., Homestead — status unmatched, held: no defensible footprint: best candidate score 5.1 at 34.9m, no convergence
