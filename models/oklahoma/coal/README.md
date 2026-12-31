# Coal County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-coal-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 5, "finished": 1, "held": 2, "queued": 0, "unmatched": 2, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [06001112](06001112/README.md) | Merchants National Bank Building | Lehigh | `0b415383-9003-43c3-9380-1de482fdc7c1` | held | HELD | [{'label': 'Final', 'scores': '3/4/4/4/2 = 3.40'}] |
| [09000214](09000214/README.md) | United States Post Office Coalgate | Coalgate | `377d912f-af8c-4d94-a107-4bbace9b0cc9` | finished | PASS | 3.8 |
| [88001382](88001382/README.md) | Coalgate School Gymnasium--Auditorium | Coalgate | `61fabcfa-98fd-4aa1-a44b-f9d804d5d328` | held | HELD | [{'label': 'Final', 'scores': '4/4/4/4/2 = 3.60'}] |

## Census refs without a sculpt script yet

- 07000257 Keel Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 82003676 Smallwood, Benjamin Franklin, House — status unmatched, held: no candidate footprint within 300m of NRHP point
