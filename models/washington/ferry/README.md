# Ferry County, Washington — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `washington-ferry-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 12 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 6
- Index counts: `{"entries": 12, "finished": 6, "held": 0, "queued": 0, "unmatched": 6, "publishableRefs": 6}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100002404](100002404/README.md) | Ferry County Courthouse | Republic | `a5d9e823-3785-4e9d-8cbb-6221f07b042a` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 3.5 (mean 3.4)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 3.5 (mean 3.4)'}] |
| [11000279](11000279/README.md) | Slagle, Jesse W. & Elizabeth, House | Republic | `fcb63cf8-e14a-4895-b979-4b0024207db9` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 3.5 (mean 3.4)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 3.5 (mean 3.4)'}] |
| [14000612](14000612/README.md) | U.S. Inspection Station--Laurier, Washington | Laurier | `f78abe79-7069-4241-bab6-82f7c07d9774` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 2.5 (mean 3.3)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 2.5 (mean 3.3)'}] |
| [79002530](79002530/README.md) | Ansorge Hotel | Curlew | `c724f84a-3386-45e2-a8fe-9a2a82c20c51` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.0 (mean 3.4)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.0 (mean 3.4)'}] |
| [82004210](82004210/README.md) | Curlew Bridge | Curlew | `049d2916-e0a6-4b4d-93df-8a83626a8815` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 2.5, features 3.5, materials/color 3.0, footprint fit 2.5 (mean 3.0)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 2.5, features 3.5, materials/color 3.0, footprint fit 2.5 (mean 3.0)'}] |
| [82004211](82004211/README.md) | Creaser Hotel | Republic | `a9dc6e34-7efc-4003-bc38-ca920d231fab` | finished | PASS | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.5 (mean 3.5)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.5 (mean 3.5)'}] |

## Census refs without a sculpt script yet

- 00000975  — status unmatched, held: —
- 14000611  — status unmatched, held: —
- 74002259  — status unmatched, held: —
- 80003998  — status unmatched, held: —
- 95000260  — status unmatched, held: —
- 95000263  — status unmatched, held: —
