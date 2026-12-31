# Gem County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-gem-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 10 · sculpt scripts: 9 · packages built: 9 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 10, "finished": 3, "held": 6, "queued": 0, "unmatched": 1, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [80001323](80001323/README.md) | Catholic Church of the Sacred Heart | Emmett | `a40fd006-b0a9-48e0-8e65-fd2b32dc69ec` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/4/2 = 2.80'}, {'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}] |
| [80001324](80001324/README.md) | Emmett Presbyterian Church | Emmett | `82ea863f-f4e2-40ec-bd61-2bae1dec514e` | held | HELD | [{'label': 'Final', 'scores': '2/3/3/4/2 = 2.80'}, {'label': 'Final', 'scores': '2/3/3/4/2 = 2.80'}] |
| [80001325](80001325/README.md) | First Baptist Church of Emmett | Emmett | `fb3544f5-4712-45bc-b493-e86789a93364` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}] |
| [80001327](80001327/README.md) | St. Mary's Episcopal Church | Emmett | `0d17add7-57c7-4766-a25e-178e2759448b` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/4 = 3.40'}, {'label': 'Final', 'scores': '3/4/3/4/4 = 3.60'}] |
| [82000345](82000345/README.md) | Bliss, F. T., House | Emmett | `beb7d07e-7d0f-4820-acb0-ab95958cdb93` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}, {'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [82000347](82000347/README.md) | Gem County Courthouse | Emmett | `fc2095dc-c5d0-44b0-a07b-7668ff11281b` | finished | PASS | 3.6 |
| [92000415](92000415/README.md) | Ola School | Ola | `d28c9753-be55-4960-9c0e-89bd42c207ad` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/4/2 = 3.20'}, {'label': 'Final', 'scores': '4/3/3/4/2 = 3.20'}] |
| [95000506](95000506/README.md) | Oregon Short Line Railway Depot | Emmett | `e7417a59-9c65-4b5b-a207-e8ab98cbab02` | finished | PASS | 3.6 |
| [97000766](97000766/README.md) | Sweet Methodist Episcopal Church | Sweet | `21220266-d02d-4c3f-8367-ddab68bb1d41` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/4/2 = 3.20'}, {'label': 'Final', 'scores': '4/3/3/4/2 = 3.20'}] |

## Census refs without a sculpt script yet

- 80001326 Methodist Episcopal Church — status unmatched, held: no defensible footprint: nearest candidate 0.0m score 90.0
