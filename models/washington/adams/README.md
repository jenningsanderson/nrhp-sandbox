# Adams County, Washington — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `washington-adams-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 12 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 6
- Index counts: `{"entries": 12, "finished": 6, "held": 0, "queued": 0, "unmatched": 6, "publishableRefs": 6}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100003256](100003256/README.md) | Adams County Courthouse | Ritzville | `f6d14d2b-ab61-45b2-9a1f-39c98df25266` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 2.5, materials/color 3.0, footprint fit 2.5 (mean 2.8)'}, {'label': 'Final', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 2.5, materials/color 3.0, footprint fit 2.5 (mean 2.8)'}] |
| [100007729](100007729/README.md) | Bassett Hardware Co. Store | Washtucna | `a7df9007-5c4e-4871-bd7f-0011d647f7ef` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 2.5, openings/bays 2.5, features 2.5, materials/color 2.5, footprint fit 3.0 (mean 2.6)'}, {'label': 'Final', 'scores': 'massing/roof 2.5, openings/bays 2.5, features 2.5, materials/color 2.5, footprint fit 3.0 (mean 2.6)'}] |
| [75001838](75001838/README.md) | Burroughs, Dr. Frank R., House | Ritzville | `1e004af9-dcb4-4ddf-9fc4-f822634442af` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.0 (mean 3.4)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.0 (mean 3.4)'}] |
| [80003996](80003996/README.md) | Greene, Nelson H., House | Ritzville | `70273679-da4a-4cf1-a162-141b2ede98e1` | finished | PASS | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.5 (mean 3.5)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.5 (mean 3.5)'}] |
| [82004192](82004192/README.md) | Ritzville Carnegie Library | Ritzville | `0e415fc8-7d45-4811-9d5c-2f2ae80e1c24` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.0 (mean 3.4)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.0 (mean 3.4)'}] |
| [94000476](94000476/README.md) | Ritzville High School | Ritzville | `c84fdaae-0b71-4b6e-9550-d971e87ce8a7` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.0 (mean 3.4)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.0 (mean 3.4)'}] |

## Census refs without a sculpt script yet

- 100003278  — status unmatched, held: —
- 100003279  — status unmatched, held: —
- 75001837  — status unmatched, held: —
- 79002524  — status unmatched, held: —
- 88000740  — status unmatched, held: —
- 90000676  — status unmatched, held: —
