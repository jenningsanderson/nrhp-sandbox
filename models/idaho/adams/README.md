# Adams County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-adams-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 7, "finished": 3, "held": 2, "queued": 0, "unmatched": 2, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [78001041](78001041/README.md) | Heigho, Col. E. M., House | New Meadows | `a84fbc12-59b5-47dd-af44-2791bdfeac99` | finished | PASS | 3.8 |
| [78001042](78001042/README.md) | Pacific and Idaho Northern Railroad Depot | New Meadows | `65f86eb8-8aa7-4339-8192-630acc9b59df` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/3/3 = 2.8'}, {'label': 'Final', 'scores': '3.5/3/3/3.5/2.5 = 3.10'}] |
| [79000769](79000769/README.md) | Meadows Schoolhouse | New Meadows | `bd2737a0-4fc4-49dc-9e6d-51153bd37c91` | finished | PASS | [{'label': 'Final', 'scores': '3/2/3/3/4 = 3.0'}, {'label': 'Final', 'scores': '4/3.5/4/3.5/3.5 = 3.70'}] |
| [87001599](87001599/README.md) | Adams County Courthouse | Council | `—` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/1 = 2.4'}, {'label': 'Final', 'scores': '3/3/3/3.5/1 = 2.70'}] |
| [92000689](92000689/README.md) | Council Ranger Station | Council | `5c569a44-1ad7-4bf0-9961-3c28a4409035` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/4 = 3.6'}] |

## Census refs without a sculpt script yet

- 100007977 Indian Mountain Fire Lookout — status unmatched, held: no candidate footprint within 300m of NRHP point
- 78001040 Huntley, A. O., Barn — status unmatched, held: no candidate footprint within 300m of NRHP point
