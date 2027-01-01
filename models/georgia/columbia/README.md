# Columbia County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-columbia-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 2, "finished": 1, "held": 0, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [78000976](78000976/README.md) | Kiokee Baptist Church | Appling | `ddf17f8f-109d-4e90-8042-bdfb170d7715` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/3/4 = 3.8'}] |

## Census refs without a sculpt script yet

- 80001005 Columbia County Courthouse — status unmatched, held: all candidates score 0, no convergence
