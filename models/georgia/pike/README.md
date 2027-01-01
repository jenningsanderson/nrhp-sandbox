# Pike County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-pike-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 4, "finished": 1, "held": 2, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100000906](100000906/README.md) | New Hebron Baptist Church | Concord | `8a214a72-262a-4b6f-b657-611ae480818a` | held | HELD | [{'label': 'Final', 'scores': '4/4/3/3/2 = 3.20'}] |
| [80001222](80001222/README.md) | Pike County Courthouse | Zebulon | `a2096c60-66d4-4637-95a0-e758613ffe70` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/4 = 3.40'}] |
| [82002458](82002458/README.md) | Strickland, R. F., Company | Concord | `767e4309-d524-445d-ae08-f26d38fa6561` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/3 = 3.80'}] |

## Census refs without a sculpt script yet

- 08000396 Barker, William, Whiskey Bonding Barn — status unmatched, held: nearest 269.8m score0
