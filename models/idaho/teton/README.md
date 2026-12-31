# Teton County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-teton-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 5, "finished": 0, "held": 2, "queued": 0, "unmatched": 3, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [87001589](87001589/README.md) | Teton County Courthouse | Driggs | `8bb94ccf-75cc-484d-9ba5-d6fa5248ba94` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.0/3.0 = 3.30'}, {'label': 'Final', 'scores': '3.5/4/3.5/3.5/2.5 = 3.40'}] |
| [95000508](95000508/README.md) | Victor Railroad Depot | Victor | `b20df829-7ff8-4b1c-be9c-572e1ab5e5bc` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.0/3.5/3.0/3.0 = 3.20'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3/2.5 = 3.20'}] |

## Census refs without a sculpt script yet

- 06000002 Hollingshead Homestead — status unmatched, held: no defensible footprint: nearest candidate 18.3m score 51.7
- 84001197 Pierre's Hole 1832 Battle Area Site — status unmatched, held: site: tier S, never forced into a building footprint
- 99001475 Spud Drive-In Theater — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
