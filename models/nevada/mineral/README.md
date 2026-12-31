# Mineral County, Nevada — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `nevada-mineral-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 4, "finished": 1, "held": 1, "queued": 0, "unmatched": 2, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02000703](02000703/README.md) | Hawthorne USO Building | Hawthorne | `e86cae06-1e50-457d-aa2d-cdeb9324e3a5` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/4/3/3/2 = 3.00'}] |
| [82003214](82003214/README.md) | Mineral County Courthouse | Hawthorne | `cbef819f-42b3-45c3-92ab-d21dc2a5cc31` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/3/4/3/4 = 3.60'}] |

## Census refs without a sculpt script yet

- 74001147 Aurora — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 99001241 Sixth Street School — status unmatched, held: no defensible footprint: nearest candidate 399.1m from NRHP point
