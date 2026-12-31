# Clark County, Kansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `kansas-clark-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 5, "finished": 1, "held": 3, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000182](01000182/README.md) | Stein House | Ashland | `2518742a-3397-4d69-ace8-122b98da37a8` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/4/3 = 3.4'}] |
| [05001245](05001245/README.md) | Ashland Grade School | Ashland | `4bda39e3-7052-4d54-934c-c7801fe75543` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/4/3 = 3.4'}] |
| [15000142](15000142/README.md) | Girl Scout Little House | Ashland | `71629fb6-6a7a-40a8-adfc-87dbadc4059e` | finished | PASS | 3.8 |
| [72000490](72000490/README.md) | Stockgrowers State Bank | Ashland | `544550cc-2d43-4c1c-b73c-508a7c3c10b0` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/2 = 3.0'}] |

## Census refs without a sculpt script yet

- 100004456 Hodson Hotel — status unmatched, held: hotel footprint missing post office rejected
