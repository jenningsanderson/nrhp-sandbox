# Forsyth County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-forsyth-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 5, "finished": 0, "held": 1, "queued": 0, "unmatched": 4, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000107](00000107/README.md) | Cumming Public School--Cumming High School | Cumming | `eba0ec8b-c106-458f-868c-88452844eb41` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/4 = 3.0'}] |

## Census refs without a sculpt script yet

- 02000658 Cumming Bandstand — status unmatched, held: structure: tier S, never forced into a building footprint
- 03000200 Fowler Family Farm — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 05000428 Cumming Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 75000593 Pool's Mill Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
