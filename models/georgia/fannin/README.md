# Fannin County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-fannin-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 4, "finished": 0, "held": 3, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [07000089](07000089/README.md) | Mineral Bluff Depot | Mineral Bluff | `99aca1cd-6ea3-430b-bf1c-b50bfd6353f6` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2/2 = 2.6'}] |
| [82002413](82002413/README.md) | Blue Ridge Depot | Blue Ridge | `09341951-2438-4212-8d54-af2eebecdfc9` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2/4 = 3.0'}] |
| [95000716](95000716/README.md) | Fannin County Courthouse | Blue Ridge | `1a73e8a5-ef73-46c9-9e43-ad97ce0e1673` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/4 = 3.4'}] |

## Census refs without a sculpt script yet

- 99000658 Baugh, James W., Homeplace — status unmatched, held: top candidates wrong buildings Blue Ridge Station/Hampton Inn
