# Greene County, North-Carolina — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-carolina-greene-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census refs: 11 · index entries: 11 · sculpt scripts: 3 · canonical packaged scripts/models: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 8
- Index counts: `{"entries": 11, "finished": 0, "held": 3, "queued": 0, "unmatched": 8, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02000131](02000131/README.md) | Coward, Edward R. and Sallie Ann, House | Ormondsville | `e6cfc655-e01f-49b4-90d0-e1bbbf9be3d9` | held | HELD | 2.6 |
| [05000377](05000377/README.md) | Zachariah School | Wooten's Crossroads | `bd706b25-465c-4fce-babb-2b7839088f31` | held | HELD | 2.8 |
| [79001712](79001712/README.md) | Greene County Courthouse | Snow Hill | `45cd28c4-f263-48af-bbf3-8a2f90866f47` | held | HELD | 2.8 |

## Census refs without a sculpt script yet

- 00001122 Snow Hill Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 03000853 Snow Hill Colored High School — status unmatched, held: nearest candidate 114.3m score 0; NRHP point ~1km east of published coordinates (35.449258,-77.683569), candidates are unrelated houses
- 05000349 Best, Benjamin W., House — status unmatched, held: nearest candidate 71.9m score 0 (337.9m2), no name/address convergence; >25m rule, not defensible
- 09000658 Snow Hill Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 14000703 Hardee House — status unmatched, held: no candidates; extant per digitized 2014 NPS nomination text, Overture footprint missing in candidate set
- 79003337 St. Barnabas Episcopal Church — status unmatched, held: nearest candidate 47.0m score 0 (161.7m2), no name convergence; >25m rule, not defensible
- 87002013 Carr, Titus W., House — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92000148 Speight--Bynum House — status unmatched, held: no candidates; extant c.1850 house, Overture footprint missing in candidate set
