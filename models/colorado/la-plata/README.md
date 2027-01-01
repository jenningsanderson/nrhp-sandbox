# La Plata County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-la-plata-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 12 · sculpt scripts: 5 · census refs without sculpt: 7
- Index counts: `{"entries": 12, "finished": 0, "held": 5, "queued": 0, "unmatched": 7, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01001119](01001119/README.md) | Durango High School | Durango | `5dece7ba-4fe8-4492-9ec7-47811f755d33` | held | HELD | 2.9 |
| [02001462](02001462/README.md) | Smiley Junior High School | Durango | `1a2698cb-0719-43a0-bbc8-27ffdba83272` | held | HELD | 2.8 |
| [79000613](79000613/README.md) | Newman Block | Durango | `7100f97f-cd42-4f3f-bba2-83bc85a5c90e` | held | HELD | 2.8 |
| [83001323](83001323/README.md) | Colorado Ute Power Plant | Durango | `862696e6-68c0-43c5-b141-9998e117bb81` | held | HELD | 3.0 |
| [96000200](96000200/README.md) | Rochester Hotel | Durango | `0169f6a1-d1bf-404f-aae5-690086c12a7a` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 08001008 Denver and Rio Grande Western Railroad Locomotive No. 315 — status unmatched, held: structure: tier S, never forced into a building footprint
- 100000787 Animas Canon Toll Road — status unmatched, held: structure: tier S, never forced into a building footprint
- 100003687 Animas City School — status unmatched, held: no candidate footprint within 300m of NRHP point
- 66000247 Durango-Silverton Narrow-Gauge Railroad — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80000907 Main Avenue Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84000024 East Third Avenue Historic Residential District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 95000534 Ochsner Hospital — status unmatched, held: no defensible footprint: nearest candidate 24.8m score 15.2
