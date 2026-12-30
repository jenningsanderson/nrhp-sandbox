# Douglas County, Washington — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `washington-douglas-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 12 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 7
- Index counts: `{"entries": 12, "finished": 5, "held": 0, "queued": 0, "unmatched": 7, "publishableRefs": 5}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [75001848](75001848/README.md) | Gallaher House | Mansfield | `ce8119bc-9e12-4134-81ce-5a1c993eaff5` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.0, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 3.5 (mean 3.3)'}, {'label': 'Final', 'scores': 'massing/roof 3.0, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 3.5 (mean 3.3)'}] |
| [75001849](75001849/README.md) | Douglas County Courthouse | Waterville | `a2abb754-9f35-4c36-a9ff-9983548d4b87` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 2.5 (mean 3.3)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 2.5 (mean 3.3)'}] |
| [82004209](82004209/README.md) | Lutheran St. Paul's Kirche | Douglas | `12a6f574-a54c-4c56-9c11-1aab8e1c95c4` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.0 (mean 3.4)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.0 (mean 3.4)'}] |
| [89000402](89000402/README.md) | Smith Hospital and Douglas County Press Building | Waterville | `3077609b-42b6-46ca-9d52-998c5ee45390` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 3.5 (mean 3.4)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 3.5 (mean 3.4)'}] |
| [94001432](94001432/README.md) | Schmidt, Christian, House | Waterville | `2ddd0d67-935d-4de4-9424-1ff7c72851b5` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 3.5 (mean 3.4)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 3.5 (mean 3.4)'}] |

## Census refs without a sculpt script yet

- 72001269  — status unmatched, held: —
- 84000170  — status unmatched, held: —
- 88000629  — status unmatched, held: —
- 88000737  — status unmatched, held: —
- 90001915  — status unmatched, held: —
- 95000632  — status unmatched, held: —
- 99000402  — status unmatched, held: —
