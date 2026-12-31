# Cimarron County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-cimarron-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 2, "finished": 0, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [84002988](84002988/README.md) | Cimarron County Courthouse | Boise City | `8691ed8a-b8fc-492e-bcd3-abce296c490c` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}] |

## Census refs without a sculpt script yet

- 66000628 Camp Nichols — status unmatched, held: site: tier S, never forced into a building footprint
