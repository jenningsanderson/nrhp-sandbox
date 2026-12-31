# Cibola County, New-Mexico — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-mexico-cibola-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 8, "finished": 0, "held": 3, "queued": 0, "unmatched": 5, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [06000150](06000150/README.md) | Bowlin's Old Crater Trading Post | Bluewater | `e0918364-d3f6-4fed-a7b1-1ee273c7d755` | held | HELD | [{'label': 'Final', 'scores': '2.5/2/2/2.5/2 = 2.20'}, {'label': 'Re-Judge', 'scores': '2.5/2.5/2.5/2.5/2 = 2.40'}, {'label': 'Re-Judge', 'scores': '2.5/2.5/3/3/2 = 2.60'}] |
| [09000817](09000817/README.md) | Acoma Curio Shop | San Fidel | `e1b0d008-3e32-4bf7-bf01-cf12713a1910` | held | HELD | [{'label': 'Final', 'scores': '3/2.5/3/3/2 = 2.70'}, {'label': 'Re-Judge', 'scores': '3/2.5/3/3/2 = 2.70'}, {'label': 'Re-Judge', 'scores': '3/3/3/2.5/2 = 2.70'}] |
| [100001715](100001715/README.md) | Charley's Automotive Service | Grants | `3cb0da4e-49e6-49aa-8239-86ee1871e2fe` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.5/2/3/2 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/3/2.5/3/2.5 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2.5 = 2.90'}] |

## Census refs without a sculpt script yet

- 100007877 St. Theresa Community Center — status unmatched, held: queued rematch: no candidate; text+photos not digitized
- 15000492 Grants-Milan Flight Service Station — status unmatched, held: queued rematch: no candidate
- 93001466 Route 66 Rural Historic District: Laguna to McCarty's — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97001394 Route 66, State maintained from Milan to Continental Divid — status unmatched, held: structure: tier S, never forced into a building footprint
- 97001398 Route 66, State Maintained from McCartys to Grants — status unmatched, held: structure: tier S, never forced into a building footprint
