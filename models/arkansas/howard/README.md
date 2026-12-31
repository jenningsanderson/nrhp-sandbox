# Howard County, Arkansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `arkansas-howard-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 13 · sculpt scripts: 6 · census refs without sculpt: 7
- Index counts: `{"entries": 13, "finished": 2, "held": 4, "queued": 0, "unmatched": 7, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [78000592](78000592/README.md) | Memphis, Paris, and Gulf Depot | Mineral Springs | `9ce6fc3f-ce23-4ac8-80c4-05b05f5d689a` | held | HELD | 3.2 |
| [78000594](78000594/README.md) | Womack-Parker House | Nashville | `b418f145-0af9-496e-bdec-064c773c0976` | finished | PASS | 3.6 |
| [90000902](90000902/README.md) | Howard County Courthouse | Nashville | `7ddc5e26-0514-4878-a6d1-877486e197c8` | held | HELD | 3.4 |
| [90001463](90001463/README.md) | Nashville American Legion Building | Nashville | `f55485bd-ebbb-47d1-a349-97d68a8f50e2` | held | HELD | 3.4 |
| [94001340](94001340/README.md) | Garrett Whiteside Hall | Nashville | `383b5f0c-29fe-4678-b460-200500c29d3f` | held | HELD | 3.4 |
| [98000913](98000913/README.md) | Nashville Post Office | Nashville | `648e66c5-75b5-471e-b128-046d10c9ea56` | finished | PASS | 4.0 |

## Census refs without a sculpt script yet

- 07000473 Mineral Springs Waterworks — status unmatched, held: structure: tier S, never forced into a building footprint
- 10000784 Nashville Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 12000022 Old Corinth Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 76000416 Ebenezer Campground — status unmatched, held: site: tier S, never forced into a building footprint
- 76000418 First Presbyterian Church — status unmatched, held: no candidate footprint within 300m of NRHP point
- 78000593 Holt, Flavius, House — status unmatched, held: no defensible footprint: nearest candidate 31.5m score 8.5
- 84000901 Holt, Elbert W., House — status unmatched, held: no defensible footprint: nearest candidate 111.4m score 0.0
