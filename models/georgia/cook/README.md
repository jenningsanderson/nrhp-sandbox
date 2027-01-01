# Cook County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-cook-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 0
- Index counts: `{"entries": 3, "finished": 0, "held": 3, "queued": 0, "unmatched": 0, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [08001319](08001319/README.md) | United States Post Office-Adel, Georgia | Adel | `097c1a8e-1a24-49f0-bdc8-37f9a8b9f479` | held | HELD | [{'label': 'Final', 'scores': '2/3/2/3/2 = 2.40'}] |
| [90000546](90000546/README.md) | SOWEGA Building | Adel | `6f72df29-5720-48f9-a36f-12e6ac7edbf6` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}] |
| [95000714](95000714/README.md) | Cook County Courthouse | Adel | `3153652f-3b47-4199-8d64-81a5fcd47ae0` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/3/2 = 2.40'}] |
