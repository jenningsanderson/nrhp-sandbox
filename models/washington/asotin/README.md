# Asotin County, Washington — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `washington-asotin-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 7, "finished": 4, "held": 0, "queued": 0, "unmatched": 3, "publishableRefs": 4}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [75001839](75001839/README.md) | Van Arsdol, C. C., House | Clarkston | `0ba6d062-ab9c-4582-821d-b01f75658674` | finished | PASS | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 4.0 (mean 3.5)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 4.0 (mean 3.5)'}] |
| [86000895](86000895/README.md) | Cloverland Garage | Cloverland | `4177df6f-4d8e-4681-b88a-fa8f4215f168` | finished | PASS | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 4.0 (mean 3.6)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 4.0, materials/color 3.5, footprint fit 4.0 (mean 3.7)'}] |
| [91000642](91000642/README.md) | US Post Office--Clarkston Main | Clarkston | `65db8442-c717-480b-a478-0cdf67ef2fa6` | finished | PASS | [{'label': 'Initial', 'scores': 'massing/roof 3.0, openings/bays 4.0, features 3.5, materials/color 3.5, footprint fit 4.5 (mean 3.7)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 4.0, features 3.5, materials/color 3.5, footprint fit 4.5 (mean 3.8)'}] |
| [95000262](95000262/README.md) | Grande Ronde River Bridge | Asotin | `b4582b0f-b104-4195-88a1-740a3fd6d041` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.5, materials/color 3.5, footprint fit 2.5 (mean 3.2)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.5, materials/color 3.5, footprint fit 2.5 (mean 3.2)'}] |

## Census refs without a sculpt script yet

- 72001266  — status unmatched, held: —
- 82004193  — status unmatched, held: —
- 82004194  — status unmatched, held: —
