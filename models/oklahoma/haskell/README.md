# Haskell County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-haskell-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 8, "finished": 1, "held": 2, "queued": 0, "unmatched": 5, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [80003265](80003265/README.md) | McCurtain, Edmund, House | Kinta | `99965885-4c6c-462f-9b04-ca30576e14f4` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}] |
| [80003266](80003266/README.md) | Tamaha Jail and Ferry Landing | Stigler | `21b9a1b1-2df9-4c00-98e7-c80bf2ce0947` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/4/3 = 3.40'}] |
| [88001384](88001384/README.md) | Stigler School Gymnasium--Auditorium | Stigler | `feabad10-b6d6-4a26-a0fe-09d2cf8d0444` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 71000661 McCurtain, Green, House — status unmatched, held: no defensible footprint: nearest candidate 107.6m score 0.0
- 80003263 Cotton Storage House — status unmatched, held: structure: tier S, never forced into a building footprint
- 80003264 Scott Store — status unmatched, held: no defensible footprint: nearest candidate 180.8m score 0.0
- 84003061 Haskell County Courthouse — status unmatched, held: no defensible footprint: nearest candidate 146.3m score 0.0
- 88001383 Kinta High School — status unmatched, held: no candidate footprint within 300m of NRHP point
