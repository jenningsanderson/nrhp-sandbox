# Comanche County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-comanche-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 35 · sculpt scripts: 18 · census refs without sculpt: 17
- Index counts: `{"entries": 35, "finished": 5, "held": 13, "queued": 0, "unmatched": 17, "publishableRefs": 5}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000243](00000243/README.md) | Federal Building and US Courthouse | Lawton | `8bdcac07-3848-4812-bb6e-93d2a6cb75f1` | finished | PASS | 3.6 |
| [07000519](07000519/README.md) | Lawton National Guard Armory | Lawton | `89d90fd8-0906-4ab9-8c9e-854e614086d5` | held | HELD | 3.0 |
| [08001148](08001148/README.md) | Douglass School | Lawton | `3dfffe8b-feb8-47d6-a1ea-56ad56f0197c` | held | HELD | 3.0 |
| [15000826](15000826/README.md) | Balloon Hanger at Henry Post Army Airfield | Fort Sill | `51aaac09-2e40-4908-a704-aa582ab8292c` | finished | PASS | 3.5 |
| [16000618](16000618/README.md) | Central Fire Station | Lawton | `3b8840c1-d168-4c67-a74b-cb755e9b4719` | held | HELD | 3.4 |
| [75001564](75001564/README.md) | Beal, Mattie, House | Lawton | `d56d83c2-f5c2-43b7-a4cb-87c3c5535e5c` | held | HELD | 3.4 |
| [76001560](76001560/README.md) | Carnegie Library | Lawton | `f3f27dc7-9ecb-45a4-8bfd-8b040c6ab298` | held | HELD | 3.4 |
| [78002230](78002230/README.md) | Meers Mining Camp | Lawton | `f6fdbd2a-ba98-4e65-b9b0-384b339dd22e` | held | HELD | 3.0 |
| [79001990](79001990/README.md) | First Presbyterian Church of Lawton | Lawton | `cc1facad-91dc-4ae6-8624-9f7470968cd8` | finished | PASS | 3.6 |
| [79001991](79001991/README.md) | Medicine Park Hotel and Annex | Medicine Park | `9971e9e9-2936-433c-983d-940b145aac69` | held | HELD | 3.2 |
| [80003261](80003261/README.md) | First State Bank of Indiahoma | Indiahoma | `8f2a3437-04f8-4f64-8fc2-ffa2986688a4` | held | HELD | 3.3 |
| [81000456](81000456/README.md) | Boulder Cabin | Cache | `9ca0ce1a-7dc9-40b2-9288-06f4b783877b` | finished | PASS | 3.5 |
| [81000457](81000457/README.md) | Buffalo Lodge | Cache | `c1ac4063-8d50-4172-abb0-ffe375db8e18` | held | HELD | 3.4 |
| [81000459](81000459/README.md) | Ingram House | Cache | `95113f57-4fa3-477d-bd1e-b3c4bc9a7597` | held | HELD | 3.5 |
| [82001494](82001494/README.md) | Mahoney-Clark House | Lawton | `6127b483-6794-4c48-8642-b7ec5c3ff198` | finished | PASS | 3.6 |
| [85000566](85000566/README.md) | First Christian Church | Lawton | `70405f30-919d-46d3-a7f3-cb701b4464d6` | held | HELD | 3.1 |
| [85000567](85000567/README.md) | Methodist Episcopal Church, South | Lawton | `272bb1f7-4a3e-49d9-953f-2d5a4df5451c` | held | HELD | 3.1 |
| [97000197](97000197/README.md) | Lawton High School | Lawton | `496a16dd-e2c8-41a7-b043-53d3a94711fa` | held | HELD | 3.0 |

## Census refs without a sculpt script yet

- 100003236 Sunset-Vogue-Blue Ribbon Apartments Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100004547 Holy City of the Wichitas Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100011494 James Carl, Sr., and Lucille Johnson Family House — status unmatched, held: no defensible footprint: nearest candidate 2.8m score 37.2
- 12000437 Comanche Indian Mission Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 66000629 Fort Sill — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 70000532 Parker, Quanah, Star House — status unmatched, held: no defensible footprint: nearest candidate 267.8m score 0.0
- 73001559 Building 309, Fort Sill Indian School — status unmatched, held: no defensible footprint: nearest candidate 214.3m score 0.0
- 74001659 Medicine Bluffs — status unmatched, held: site: tier S, never forced into a building footprint
- 74001660 Old Tower Two — status unmatched, held: structure: tier S, never forced into a building footprint
- 75001563 General Officers Quarters — status unmatched, held: no defensible footprint: nearest candidate 253.0m score 0.0
- 76001559 Penateka — status unmatched, held: no defensible footprint: nearest candidate 230.5m score 0.0
- 77001510 Indian Cemeteries — status unmatched, held: site: tier S, never forced into a building footprint
- 78002228 Blockhouse on Signal Mountain — status unmatched, held: no candidate footprint within 300m of NRHP point
- 78002229 Chiefs Knoll — status unmatched, held: site: tier S, never forced into a building footprint
- 78002231 Post, Henry, Air Field — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 81000455 Arrastra Site — status unmatched, held: site: tier S, never forced into a building footprint
- 81000458 Ferguson House — status unmatched, held: no defensible footprint: nearest candidate 27.3m score 12.7
