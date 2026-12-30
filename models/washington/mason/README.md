# Mason County, Washington — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `washington-mason-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 16 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 12
- Index counts: `{"entries": 16, "finished": 4, "held": 0, "queued": 0, "unmatched": 12, "publishableRefs": 4}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100002940](100002940/README.md) | Ebenezer Congregational Church | Allyn | `5d6aed33-8391-438d-9143-a20797b96a6a` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 2.5 (mean 3.3)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 2.5 (mean 3.3)'}] |
| [12001160](12001160/README.md) | Mason County Courthouse | Shelton | `e103f16a-8503-428b-81b3-306e8d90f09a` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 3.5 (mean 3.4)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 3.5 (mean 3.4)'}] |
| [83003348](83003348/README.md) | Shelton Public Library and Town Hall | Shelton | `ff286dee-5ea0-413e-a2d0-ca95be8aae7a` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.0 (mean 3.4)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.0 (mean 3.4)'}] |
| [84003532](84003532/README.md) | Simpson Logging Company Locomotive No. 7 and Peninsular Railway Caboose No. 700 | Shelton | `2ecae1ab-20df-4874-8e3d-9468f6c8a3bb` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.0, openings/bays 2.5, features 3.5, materials/color 3.0, footprint fit 1.5 (mean 2.7)'}, {'label': 'Final', 'scores': 'massing/roof 3.0, openings/bays 2.5, features 3.5, materials/color 3.0, footprint fit 1.5 (mean 2.7)'}] |

## Census refs without a sculpt script yet

- 10000255  — status unmatched, held: —
- 12001222  — status unmatched, held: —
- 14000614  — status unmatched, held: —
- 14001244  — status unmatched, held: —
- 82004262  — status unmatched, held: —
- 82004263  — status unmatched, held: —
- 82004264  — status unmatched, held: —
- 82004265  — status unmatched, held: —
- 82004266  — status unmatched, held: —
- 88002757  — status unmatched, held: —
- 88002759  — status unmatched, held: —
- 89000212  — status unmatched, held: —
