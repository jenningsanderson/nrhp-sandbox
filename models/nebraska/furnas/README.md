# Furnas County, Nebraska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `nebraska-furnas-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 2, "finished": 0, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [99001388](99001388/README.md) | Faling, W.H., House | Cambridge | `c6ebe96b-1265-4664-94a7-317009920887` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.0'}] |

## Census refs without a sculpt script yet

- 92000763 Cambridge State Aid Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
