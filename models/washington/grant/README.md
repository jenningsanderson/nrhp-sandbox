# Grant County, Washington — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `washington-grant-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 8, "finished": 5, "held": 0, "queued": 0, "unmatched": 3, "publishableRefs": 5}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [08001201](08001201/README.md) | Reiman, Samuel and Katherine, House | Quincy | `0edbb150-fd77-453d-a3f8-f7d3bdd87f42` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 3.0 (mean 3.3)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 3.0 (mean 3.3)'}] |
| [09001217](09001217/README.md) | Hartline School | Hartline | `78a4ae85-f02a-45d9-aa5e-7fc010299773` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.0 (mean 3.4)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.0 (mean 3.4)'}] |
| [100004099](100004099/README.md) | Columbia Basin Project Irrigation Division Headquarters Office | Ephrata | `b1e52263-e0e7-4aad-9cb0-0116d3b70ac7` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 2.5 (mean 3.2)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 2.5 (mean 3.2)'}] |
| [75001850](75001850/README.md) | Grant County Courthouse | Ephrata | `9577d1c9-175b-4ef0-8149-a68b1a67227d` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 2.5 (mean 3.3)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 2.5 (mean 3.3)'}] |
| [97001082](97001082/README.md) | Bell Hotel | Ephrata | `1822c129-d5bb-4401-b189-e3ddfdb4a7bf` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.0, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 3.0 (mean 3.2)'}, {'label': 'Final', 'scores': 'massing/roof 3.0, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 3.0 (mean 3.2)'}] |

## Census refs without a sculpt script yet

- 75001851  — status unmatched, held: —
- 82004214  — status unmatched, held: —
- 90001606  — status unmatched, held: —
