# Rooks County, Kansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `kansas-rooks-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 3, "finished": 1, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02000400](02000400/README.md) | Rooks County Courthouse | Stockton | `ed98a7e7-23a9-49da-a098-1172cfe8ee0b` | finished | PASS | 4.2 |
| [05001203](05001203/README.md) | St. Joseph Catholic Church | Damar | `ca369f7f-b03d-440b-9550-3a60267239ed` | held | HELD | [{'label': 'Final', 'scores': '4/4/4/4/2 = 3.60'}] |

## Census refs without a sculpt script yet

- 05000555 Rooks County Record Building — status unmatched, held: demolished Dec 2013, removed from NRHP 2017, site now park; no extant footprint
