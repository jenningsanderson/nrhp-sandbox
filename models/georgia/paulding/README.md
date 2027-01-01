# Paulding County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-paulding-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 4, "finished": 0, "held": 2, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000494](01000494/README.md) | Hiram Colored School | Hiram | `e9f875d8-4d8b-4c7d-be56-6462e266a1fb` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2/4 = 3.0'}] |
| [80001218](80001218/README.md) | Paulding County Courthouse | Dallas | `fc68e978-1694-421c-9747-63ae5764b88e` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2/3 = 2.8'}] |

## Census refs without a sculpt script yet

- 12000411 Fannin--Cooper Farm — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 73000637 Pickett's Mill Battlefield Site — status unmatched, held: site: tier S, never forced into a building footprint
