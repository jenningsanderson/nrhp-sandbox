# Dakota County, Nebraska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `nebraska-dakota-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 4, "finished": 0, "held": 2, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [77000826](77000826/README.md) | O'Connor, Cornelius, House | Homer | `90286e91-d828-4723-9d11-cc4b317c3c2b` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.0'}] |
| [86000387](86000387/README.md) | Meisch House | South Sioux City | `84698ccb-9a03-4833-8bff-20860ef5db68` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/2 = 3.0'}] |

## Census refs without a sculpt script yet

- 06000993 Bonderson, Ben, Farm — status unmatched, held: farmhouse footprint absent from candidates; candidates are sheds/outbuildings west/north, farmhouse east of lane per Section 7; rematch needed
- 69000129 Emmanuel Lutheran Church — status unmatched, held: no candidate meets criteria; nearest 25.7m score14.3 unverified; rematch needed
