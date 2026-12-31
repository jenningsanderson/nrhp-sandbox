# Yukon-Koyukuk County, Alaska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `alaska-yukon-koyukuk-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 32 · sculpt scripts: 13 · packages built: 13 · package failures: 0 · census refs without sculpt: 19
- Index counts: `{"entries": 32, "finished": 6, "held": 7, "queued": 0, "unmatched": 19, "publishableRefs": 6}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100006832](100006832/README.md) | Alaska Road Commission Shelter Cabin-Fritz’s | Ophir | `90f741ac-738d-4d02-afd0-a08e198ad4b3` | held | HELD | 2.9 |
| [77000229](77000229/README.md) | Nenana Depot | Nenana | `aa20041e-5bea-480c-8197-419abcbeb617` | finished | PASS | 3.7 |
| [77001578](77001578/README.md) | Mission Church | Arctic Village | `9d324536-4ecb-4305-82b0-335ea2f190f1` | finished | PASS | 3.5 |
| [80004584](80004584/README.md) | Presentation of Our Lord Chapel | Nikolai | `69ae8fef-a531-4da2-9280-eed77a951af5` | finished | PASS | 3.5 |
| [82004898](82004898/README.md) | Ruby Roadhouse | Ruby | `f75fbc0b-2c5a-4b52-8df3-bb3aad13ddb9` | held | HELD | 3.1 |
| [86003206](86003206/README.md) | Sanctuary River Cabin No. 31 | Denali National Park & Preserve | `2deca14f-0a51-4199-b601-5becf8a65d07` | finished | PASS | 3.9 |
| [86003207](86003207/README.md) | Toklat Ranger Station--Pearson Cabin No. 4 | Denali National Park & Preserve | `b0f8f39d-1e42-4a7f-aeff-d008c9d1b3d1` | held | HELD | 3.3 |
| [86003208](86003208/README.md) | Igloo Creek Cabin No. 25 | Denali National Park & Preserve | `090e5714-7578-4202-97fc-bd4af91407bc` | finished | PASS | 3.9 |
| [86003209](86003209/README.md) | Upper East Fork Cabin No. 29 | Denali National Park & Preserve | `f433224b-36e8-4891-960d-7a0f4a91c173` | held | HELD | 3.3 |
| [86003219](86003219/README.md) | Upper Windy Creek Ranger Cabin No. 7 | Denali National Park & Preserve | `16f0932c-d924-4b11-bb97-3fbbcfcbb2c7` | finished | PASS | 3.6 |
| [87001202](87001202/README.md) | Slaven, Frank, Roadhouse | Eagle | `4aa8dad5-27b4-4655-a2a9-fe2558ed1cf3` | held | HELD | 3.3 |
| [97000401](97000401/README.md) | Bettles Lodge | Bettles | `ff0b6f30-5860-44ad-bd7e-5b2dae23d944` | held | HELD | 3.0 |
| [97001585](97001585/README.md) | Sourdough Inn | Fort Yukon | `b9b4b77b-1c93-4df5-b630-84e962f03f5e` | held | HELD | 3.3 |

## Census refs without a sculpt script yet

- 77000227 Susitna River Bridge — status unmatched, held: structure: tier S, buildings first, never forced into a footprint this run
- 77000230 Tanana Mission — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78000539 Old Mission House — status unmatched, held: documented 40x35ft main + 44.5x27.5ft addition 2.5-story log L not standing at original location, destroyed or relocated unclear (Wikipedia Old Mission House, checked 2026-12-30); candidates 230m+ away, tier C
- 78003431 Central House — status unmatched, held: documented two-story log 52x20ft Central House collapsed/razed early 1990s, remains only (Wikipedia, checked 2026-12-30); no defensible footprint, tier C
- 80004572 Christ Church Mission — status unmatched, held: CB2 Christ Church Mission (log/shingled church with bell tower + 36x72ft two-story Mission Building); candidates 245m+ away in dense Anvik village, identity not separable, tier C
- 86003211 Upper Toklat River Cabin No. 24 — status unmatched, held: Upper Toklat Cabin No.24: only named Toklat Patrol Cabin footprint is duplicate claim with Pearson Cabin No.4 (86003207, 15.7m) and assigned there; no second defensible footprint at 55m claim, tier C
- 86003214 Lower East Fork Ranger Cabin No. 9 — status unmatched, held: remote Denali patrol cabin 11ft10inx14ft log, no Overture candidates, tier C
- 86003217 Ewe Creek Ranger Cabin No. 8 — status unmatched, held: remote Denali patrol cabin, no Overture candidates, tier C
- 86003222 Lower Toklat River Ranger Cabin No. 18 — status unmatched, held: remote Denali patrol cabin 12x14ft, no Overture candidates, tier C
- 86003225 Riley Creek Ranger Cabin No. 20 — status unmatched, held: remote Denali patrol cabin 12x14ft; only candidate 176m unnamed, identity not defensible, tier C
- 86003227 Sushana River Ranger Cabin No. 17 — status unmatched, held: remote Denali patrol cabin 12x14ft, no Overture candidates, tier C
- 86003229 Lower Windy Creek Ranger Cabin No. 15 — status unmatched, held: remote Denali two-room patrol cabin 12x22ft, no Overture candidates, tier C
- 86003231 Moose Creek Ranger Cabin No. 19 — status unmatched, held: remote Denali two-room patrol cabin 12x22ft, no Overture candidates, tier C
- 87000975 Mount McKinley National Park Headquarters District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87001199 McGregor, George, Cabin — status unmatched, held: McGregor Cabin 14x14ft unpeeled log; nearby footprints are Slaven roadhouse site buildings, documented cabin footprint absent, tier C
- 87001201 Woodchopper Roadhouse — status unmatched, held: structure: tier S, buildings first, never forced into a footprint this run
- 87001204 Beiderman, Ed, Fish Camp — status unmatched, held: Beiderman Fish Camp main cabin 17ft6inx31ft log, no Overture candidates, tier C
- 88000402 Tolovana Roadhouse — status unmatched, held: Tolovana Roadhouse 25x88ft single-story log cluster, ruins/eroded, no Overture candidates, tier C
- 95000573 Coal Creek Historic Mining District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
