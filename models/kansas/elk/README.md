# Elk County, Kansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `kansas-elk-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 5, "finished": 3, "held": 0, "queued": 0, "unmatched": 2, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [09000227](09000227/README.md) | Elk County Courthouse | Howard | `3d99837d-aa23-4c55-b1a1-71a17f8438f8` | finished | PASS | 3.6 |
| [100005948](100005948/README.md) | Howard National Bank | Howard | `75e4a0d7-cc20-481d-947d-a90bee35cb93` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4/3.5/3/4 = 3.6'}] |
| [100009705](100009705/README.md) | Elk Falls High School Gymnasium | Elk Falls | `29ebc425-ea8a-4532-a678-b14dba120ee5` | finished | PASS | [{'label': 'Final', 'scores': '4/3.5/3.5/4/3 = 3.6'}] |

## Census refs without a sculpt script yet

- 02000764 Grenola Mill and Elevator — status unmatched, held: nearest 128m scores0
- 94000403 Elk Falls Pratt Truss Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
