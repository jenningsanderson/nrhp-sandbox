# Decatur County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-decatur-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 7, "finished": 3, "held": 1, "queued": 0, "unmatched": 3, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [76000759](76000759/README.md) | Union Church | Davis City | `1518a327-5b05-43ea-88c5-8020e70b487d` | finished | PASS | 3.5 |
| [78001214](78001214/README.md) | Stearns, C. S., House | Garden Grove | `7ba408e3-4253-4633-901b-9380f342210c` | held | HELD | 3.1 |
| [81000233](81000233/README.md) | Decatur County Courthouse | Leon | `f40fdcd4-eeb0-4d76-bc4b-c413d87eac93` | finished | PASS | 3.5 |
| [90001856](90001856/README.md) | McClung, J. J., House | Garden Grove | `f9618986-e977-4203-b280-5a5a629f99ed` | finished | PASS | 3.5 |

## Census refs without a sculpt script yet

- 83000350 Liberty Hall — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 91001827 Missouri, Iowa & Nebraska Railway Co. Depot--Weldon — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 98000794 Grand River Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
