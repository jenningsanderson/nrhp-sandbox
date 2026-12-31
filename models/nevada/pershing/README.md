# Pershing County, Nevada — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `nevada-pershing-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 5, "finished": 1, "held": 2, "queued": 0, "unmatched": 2, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [04000300](04000300/README.md) | Central Pacific Railroad Depot | Lovelock | `9f78bc83-4251-4196-a0ff-f5c9f982df74` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/4/4/3/3 = 3.40'}] |
| [81000384](81000384/README.md) | Marzen House | Lovelock | `82fa3191-1429-4f20-8da5-5e78fa630c49` | held | HELD | [{'label': 'Final', 'scores': '4/4/3/4/2 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/3/4/3/2 = 3.20'}] |
| [90000134](90000134/README.md) | US Post Office--Lovelock Main | Lovelock | `9af5637e-0438-4f54-a96a-bfbda28a03de` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/5 = 4.00'}] |

## Census refs without a sculpt script yet

- 86001077 Pershing County Courthouse — status unmatched, held: no candidate footprint within 300m of NRHP point
- 91001528 Vocational--Agriculture Building — status unmatched, held: no candidate footprint within 300m of NRHP point
