# Choctaw County, Mississippi — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `mississippi-choctaw-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 2 · census refs without sculpt: 1
- Index counts: `{"entries": 3, "finished": 1, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [83000950](83000950/README.md) | Drane, Col. James, House | French Camp | `995e65f9-79ed-4241-8b17-4828ab6c15e3` | finished | PASS | 3.6 |
| [97001378](97001378/README.md) | Weir, Col. John, House | Weir | `ae5c2b4f-b288-496f-a866-412e148f4690` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

- 76000159 Old Natchez Trace (230-3H) — status unmatched, held: structure: tier S, never forced into a building footprint
