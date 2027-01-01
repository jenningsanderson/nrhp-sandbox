# Wayne County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-wayne-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 4, "finished": 2, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [80001261](80001261/README.md) | Wayne County Courthouse | Jesup | `7fc51e25-7d23-4ebd-a697-01ae6f7fad9c` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/3/4 = 3.80'}] |
| [89001212](89001212/README.md) | Carter, Leonard, House | Jesup | `8b111605-1b30-441b-a257-38ddb1a3038a` | finished | PASS | [{'label': 'Final', 'scores': '3/4/4/3/4 = 3.60'}] |
| [98001484](98001484/README.md) | Ritch--Carter--Martin House | Odum | `d2056bc6-2d07-441f-957a-2376cccaab48` | held | HELD | [{'label': 'Final', 'scores': '3/4/4/3/3 = 3.40'}] |

## Census refs without a sculpt script yet

- 93000944 Trowell, John W. C., House — status unmatched, held: point-in is First Baptist Church 4178m2 rejected
