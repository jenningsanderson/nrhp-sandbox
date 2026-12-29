# Cascade County, Montana — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `montana-cascade-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 22 · sculpt scripts: 21 · packages built: 21 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 22, "finished": 21, "held": 1, "queued": 0, "publishableRefs": 21}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00001568](00001568/README.md) | Masonic Temple | Great Falls | `5b654b05-ead9-4196-8f2e-3723d667237c` | finished | unjudged-legacy | — |
| [03000089](03000089/README.md) | Neihart School | Neihart | `11c7566b-c18d-4c4c-a9d0-7d7b9efff68e` | finished | unjudged-legacy | — |
| [03000924](03000924/README.md) | Union Bethel African Methodist Episcopal Church | Great Falls | `5560b269-83f6-4b44-aa5f-702b45500cd2` | finished | unjudged-legacy | — |
| [03001329](03001329/README.md) | First United Methodist Church Parsonage | Great Falls | `f3b1ecb1-4997-484c-baec-d8a6fc87ba61` | finished | unjudged-legacy | — |
| [05001408](05001408/README.md) | Russell, Charlie and Nancy, Honeymoon Cabin | Cascade | `baa51687-9d04-45a8-ab1c-9aaa13f02cd3` | finished | unjudged-legacy | — |
| [100010108](100010108/README.md) | Baatz Block | Great Falls | `b9ed7183-14e2-42c7-99df-8b5113c7d347` | finished | unjudged-legacy | — |
| [100012075](100012075/README.md) | Franklin School | Great Falls | `ed681c7e-5c21-4cc6-8e48-80c00ed812ca` | finished | unjudged-legacy | — |
| [66000430](66000430/README.md) | Russell, Charles M., House and Studio | Great Falls | `090d6dba-4f32-4d0f-8f12-27b2703ef56b` | finished | unjudged-legacy | — |
| [76001120](76001120/README.md) | Great Falls Central High School | Great Falls | `77668623-8208-4273-83c6-d146e8204a91` | finished | unjudged-legacy | — |
| [79001399](79001399/README.md) | Adam's, J. C., Stone Barn | Sun River | `b22561e9-6e57-4ab8-abe4-cdc0936a7c4d` | finished | unjudged-legacy | — |
| [80002400](80002400/README.md) | Belt Jail | Belt | `f7588331-79f6-44a5-9206-ce11a93c94d4` | finished | unjudged-legacy | — |
| [80002401](80002401/README.md) | Cascade County Courthouse | Great Falls | `88d4d0ef-0481-419f-a1db-1403fa2f2cd7` | finished | unjudged-legacy | — |
| [80002402](80002402/README.md) | Collins, Timothy Edwards, Mansion | Great Falls | `534cfb90-8c9a-480e-b5ac-573839a27d05` | finished | unjudged-legacy | — |
| [84002447](84002447/README.md) | Margaret Block | Great Falls | `0e0cb1a1-1002-45d1-8069-2ec58293b7b2` | finished | unjudged-legacy | — |
| [85002165](85002165/README.md) | Roberts Building | Great Falls | `a9310083-b1dd-40ac-89ad-c0fd6cdfbf92` | finished | unjudged-legacy | — |
| [86000583](86000583/README.md) | Randall, Harry E., House | Great Falls | `159088eb-9158-4e70-846d-1877ac721a21` | finished | unjudged-legacy | — |
| [86000681](86000681/README.md) | US Post Office and Courthouse--Great Falls | Great Falls | `39dfd9dd-ed3d-48ae-a243-6d2342cf4daf` | finished | unjudged-legacy | — |
| [88001119](88001119/README.md) | Chicago, Milwaukee and St. Paul Passenger Depot | Great Falls | `9aba6d45-14a3-4c3a-9722-44220da5f294` | finished | unjudged-legacy (independent review recorded, no verdict) | — |
| [90001215](90001215/README.md) | Ford, Lee M., House | Great Falls | `7846f20d-a408-4203-afab-6c702dfd45dd` | finished | unjudged-legacy | — |
| [91001446](91001446/README.md) | Arvon Block | Great Falls | `b381096d-4db2-477f-8344-ba883f79effa` | finished | unjudged-legacy | — |
| [91001447](91001447/README.md) | Ursuline Academy | Great Falls | `ac6c592a-90ee-4899-a635-c32832852df5` | finished | unjudged-legacy | — |

## Census refs without a sculpt script yet

- 84002452  — status held, held: No defensible footprint in latest Overture 2026-12-16.0: place point 39m from NRHP point with no footprint, nearest buildings 211m+ NE ranch cluster. Held unmatched census entry, no model file.
