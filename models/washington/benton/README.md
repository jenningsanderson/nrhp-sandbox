# Benton County, Washington — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `washington-benton-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 7, "finished": 6, "held": 0, "queued": 0, "unmatched": 1, "publishableRefs": 6}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100010893](100010893/README.md) | Post Office and Federal Office Building | Richland | `ec7e101a-461d-4780-a3e1-2867883a642f` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 2.5, openings/bays 2.5, features 2.5, materials/color 2.5, footprint fit 1.5 (mean 2.3)'}, {'label': 'Final', 'scores': 'massing/roof 2.5, openings/bays 2.5, features 2.5, materials/color 2.5, footprint fit 1.5 (mean 2.3)'}] |
| [100011980](100011980/README.md) | Kennewick Fruit & Produce Company Building | Kennewick | `bc5f0847-9bc4-48d8-86f7-30d5ca70bcf8` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 2.5, openings/bays 2.5, features 2.5, materials/color 2.5, footprint fit 4.0 (mean 2.8)'}, {'label': 'Final', 'scores': 'massing/roof 2.5, openings/bays 2.5, features 2.5, materials/color 2.5, footprint fit 4.0 (mean 2.8)'}] |
| [76001869](76001869/README.md) | Benton County Courthouse | Prosser | `071cb8fc-8b1b-4438-96e4-04af7ec7686d` | finished | PASS | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 4.0, features 3.5, materials/color 3.5, footprint fit 4.5 (mean 3.8)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 4.0, features 3.5, materials/color 3.5, footprint fit 4.5 (mean 3.8)'}] |
| [89002096](89002096/README.md) | Carey, J. W., House | Prosser | `6c956e03-6ac7-42df-9ed8-65854e7409b0` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 2.5 (mean 3.3)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 2.5 (mean 3.3)'}] |
| [91000653](91000653/README.md) | US Post Office--Prosser Main | Prosser | `31b1c5c4-a5db-40bb-add3-09cf5861a5ef` | finished | PASS | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 4.0, features 3.5, materials/color 3.5, footprint fit 3.0 (mean 3.5)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 4.0, features 3.5, materials/color 3.5, footprint fit 3.0 (mean 3.5)'}] |
| [92000245](92000245/README.md) | Hanford B Reactor | Richland | `0823f504-f378-4767-ab77-61d2d79e8f57` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 2.5, features 3.5, materials/color 3.5, footprint fit 2.5 (mean 3.1)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 2.5, features 3.5, materials/color 3.5, footprint fit 2.5 (mean 3.1)'}] |

## Census refs without a sculpt script yet

- 04000315  — status unmatched, held: —
