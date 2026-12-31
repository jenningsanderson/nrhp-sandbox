# Gove County, Kansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `kansas-gove-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 5, "finished": 0, "held": 1, "queued": 0, "unmatched": 4, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [80001467](80001467/README.md) | Grainfield Opera House | Grainfield | `4e1f6cc5-83c3-48dc-8c7f-3900fbf48e03` | held | HELD | [{'label': 'Final', 'scores': '3/3.5/3/3/4 = 3.3'}] |

## Census refs without a sculpt script yet

- 08000303 Oxley Barn — status unmatched, held: nearest granary rejected
- 10000452 Beamer Barn — status unmatched, held: zero candidates
- 13000878 Benson Culvert — status unmatched, held: structure: tier S, never forced into a building footprint
- 13000879 Jenkins Culvert — status unmatched, held: structure: tier S, never forced into a building footprint
