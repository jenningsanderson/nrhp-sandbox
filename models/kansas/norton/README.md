# Norton County, Kansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `kansas-norton-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 4, "finished": 0, "held": 1, "queued": 0, "unmatched": 3, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [04000684](04000684/README.md) | Barbeau House | Lenora | `3f8bb9c8-eeaa-4544-9748-7b904565793a` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}] |

## Census refs without a sculpt script yet

- 03000366 North Fork Solomon River Lattice Truss Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 10001144 Norton Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 89002191 West Sappa Creek Lattice — status unmatched, held: structure: tier S, never forced into a building footprint
