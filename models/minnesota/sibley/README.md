# Sibley County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-sibley-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 7, "finished": 0, "held": 4, "queued": 0, "unmatched": 3, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [79001255](79001255/README.md) | Sibley County Courthouse--1879 | Henderson | `3bebe843-d1d1-426d-b882-59f321f47c33` | held | HELD | 3.2 |
| [82003036](82003036/README.md) | Gibbon Village Hall | Gibbon | `ea50bd49-1c98-487e-afde-08260d1f1bd8` | held | HELD | 3.1 |
| [82003037](82003037/README.md) | Poehler, August F., House | Henderson | `60b0f0a3-5a10-4c76-b09a-7a27ecfe52f2` | held | HELD | 2.9 |
| [88003071](88003071/README.md) | Sibley County Courthouse and Sheriff's Residence and Jail | Gaylord | `47610932-4a3e-44af-b2a2-3f820ca8e5bb` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

- 11001085 Gaylord City Park — status unmatched, held: site: tier S, never forced into a building footprint
- 88002834 Henderson Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88003085 Church of St. Thomas — status unmatched, held: no candidate footprint within 300m of NRHP point
