# Sioux County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-sioux-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 0
- Index counts: `{"entries": 4, "finished": 3, "held": 1, "queued": 0, "unmatched": 0, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [09000107](09000107/README.md) | Hawarden City Hall, Fire Station and Auditorium | Hawarden | `74c21ea1-c991-4554-8c83-3e42f4b93bed` | finished | PASS | [{'label': 'Judge table', 'scores': '3.5 / 4.0 / 3.5 / 3.5 / 3.5 / 3.60 (footprint/massing/roof/facade/identity/mean)'}] |
| [75000698](75000698/README.md) | Zwemer Hall, Northwestern College | Orange City | `85d9236d-d78e-4a66-a630-1561587334ec` | held | HELD | [{'label': 'Judge table', 'scores': '3.0 / 3.5 / 3.5 / 3.0 / 2.5 / 3.10 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.5 / 3.0 / 3.5 / 3.5 / 2.5 / 3.20 (footprint/massing/roof/facade/identity/mean)'}] |
| [77000559](77000559/README.md) | Sioux County Courthouse | Orange City | `2da5a1ce-828e-4ca9-b52c-251a1d0ad381` | finished | PASS | [{'label': 'Judge table', 'scores': '3.5 / 3.5 / 3.5 / 3.5 / 4.0 / 3.60 (footprint/massing/roof/facade/identity/mean)'}] |
| [92001743](92001743/README.md) | Fleshman, Charles M. and Emma M. Fischer, House | Hawarden | `27c2e789-dba4-482e-90ee-532ea6902e72` | finished | PASS | [{'label': 'Judge table', 'scores': '3.5 / 3.5 / 4.0 / 3.5 / 3.0 / 3.50 (footprint/massing/roof/facade/identity/mean)'}] |
