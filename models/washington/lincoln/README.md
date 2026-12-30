# Lincoln County, Washington — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `washington-lincoln-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 8, "finished": 4, "held": 0, "queued": 0, "unmatched": 4, "publishableRefs": 4}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [06000137](06000137/README.md) | Almira Hotel | Almira | `69c52452-9117-4c8a-ae84-113ea8f92eca` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 2.0 (mean 3.1)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 2.0 (mean 3.1)'}] |
| [10001044](10001044/README.md) | Lincoln Hotel | Harrington | `9faeb1bd-821e-4552-a360-56e80ebf56d4` | finished | PASS | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 4.0 (mean 3.5)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 4.0 (mean 3.5)'}] |
| [90000675](90000675/README.md) | Mary Queen of Heaven Roman Catholic Church | Sprague | `e877aaf6-83aa-4aa8-aa95-a4365dbfe733` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.0 (mean 3.4)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.0 (mean 3.4)'}] |
| [92001288](92001288/README.md) | Harrington Bank Block and Opera House | Harrington | `afc5a19c-3ccc-4c4f-8f02-324cbea0b045` | finished | PASS | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 4.5 (mean 3.7)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 4.5 (mean 3.7)'}] |

## Census refs without a sculpt script yet

- 09000579  — status unmatched, held: —
- 88002621  — status unmatched, held: —
- 95000261  — status unmatched, held: —
- 95000628  — status unmatched, held: —
