# Cass County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-cass-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 38 · sculpt scripts: 25 · packages built: 25 · package failures: 0 · census refs without sculpt: 13
- Index counts: `{"entries": 38, "finished": 1, "held": 24, "queued": 0, "unmatched": 13, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000501](01000501/README.md) | 1916 Buffalo High School | Buffalo | `df9871d5-21d4-4c63-abc3-80380b0e866b` | held | HELD | 3.4 |
| [07000016](07000016/README.md) | Union Storage & Transfer Cold Storage Warehouse and Armour Creamery Building | Fargo | `3169790e-3911-4932-938e-d37f16293c1c` | held | HELD | 2.5 |
| [100001221](100001221/README.md) | Anderson, George and Beth, House | Fargo | `bc25f230-3a8a-456e-a31d-434c691fd0aa` | held | HELD | 3.1 |
| [100006635](100006635/README.md) | Federal Building and U.S. Post Office | Fargo | `89613313-2dcc-4afc-a6c4-8eb40f144bd9` | held | HELD | 2.6 |
| [100011895](100011895/README.md) | First Presbyterian Church | Fargo | `968b74aa-51cd-4c11-8d5e-449a42ace3dc` | held | HELD | 2.9 |
| [12000881](12000881/README.md) | Wilson, Woodrow, School | Fargo | `ab98b60f-2cf6-4854-817d-ef902100337f` | held | HELD | 2.9 |
| [16000821](16000821/README.md) | Black Building | Fargo | `785d253e-584a-4a32-ae4c-d0549994cb34` | held | HELD | 3.2 |
| [75001304](75001304/README.md) | Northern Pacific Railway Depot | Fargo | `5a2af689-f8dd-46a3-840c-9adf2c0b34c8` | held | HELD | 2.8 |
| [79001770](79001770/README.md) | Grand Lodge of North Dakota, Ancient Order of United Workmen | Fargo | `698be398-414d-459c-90b1-037f42e02b13` | held | HELD | 3.0 |
| [79001771](79001771/README.md) | Masonic Block | Fargo | `ba523466-ad44-408b-9f43-5460b6bc3e09` | held | HELD | 3.1 |
| [79003725](79003725/README.md) | DeLendrecie's Department Store | Fargo | `d8745cb4-ddd8-4631-a8bf-87a4985b9c72` | held | HELD | 3.4 |
| [79003726](79003726/README.md) | Lewis House | Fargo | `bfa53766-5694-48f9-8a74-62deef0d168b` | held | HELD | 3.0 |
| [80004282](80004282/README.md) | Dibley House | Fargo | `e651099b-e26a-4510-aaf8-43c0e8fe06a4` | held | HELD | 3.2 |
| [82001312](82001312/README.md) | Fargo Theatre Building | Fargo | `b0b4874a-0593-4d1b-9dad-f9f654520801` | held | HELD | 3.0 |
| [83001930](83001930/README.md) | Knerr Block, Floyd Block, McHench Building and Webster and Cole Building | Fargo | `0c364cd6-393d-4bab-85c0-ed41d1f1fed4` | held | HELD | 2.9 |
| [83001931](83001931/README.md) | Powers Hotel | Fargo | `613ee531-c972-4600-8c50-d808cae2f40d` | held | HELD | 3.2 |
| [83004062](83004062/README.md) | Cass County Courthouse | Fargo | `6fd5e1ee-3aac-45ca-8f95-03c03b7e08d8` | held | HELD | 3.4 |
| [86003740](86003740/README.md) | Holes, James, House | Fargo | `4e067bba-7dfb-47af-b2ce-078655f373eb` | held | HELD | 3.3 |
| [86003741](86003741/README.md) | Fargo City Detention Hospital | Fargo | `15bb5b1a-eeb2-45bd-881d-b6cffbd09ce0` | held | HELD | 2.9 |
| [88000982](88000982/README.md) | Barrington Apartments | Fargo | `ca9d95eb-8b47-4043-835a-a3e4014d595c` | held | HELD | 3.3 |
| [89002304](89002304/README.md) | Watts Free Library | Leonard | `e59cb694-e1c0-48e7-882d-a878941544be` | held | HELD | 2.9 |
| [92001609](92001609/README.md) | St. Stephen's Episcopal Church | Casselton | `96b4773c-603e-44e0-9516-15a64eb43f4b` | held | HELD | 3.5 |
| [93001478](93001478/README.md) | Pence Automobile Company Warehouse | Fargo | `f5179960-def9-409c-a2ea-8b5f4f165409` | finished | PASS | 3.5 |
| [94001073](94001073/README.md) | Lindemann, Robert, House | Enderlin | `d0b45c64-ee94-4534-a3a2-a95059f6fba9` | held | HELD | 3.1 |
| [96000311](96000311/README.md) | Old Stone Church | Buffalo | `5b9f6b88-1ca1-48c2-afbd-94ffdcabb6cf` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 100007495 Fargo-Moorhead YMCA Sign — status unmatched, held: object: Fargo-Moorhead YMCA Sign census only, not a building footprint
- 11000744 Fargo Oak Grove Residential Historic District — status unmatched, held: district: Fargo Oak Grove Residential Historic District census only, never forced into a building footprint
- 15000825 Beebe, M.E., Historic District — status unmatched, held: district: Beebe, M.E., Historic District census only, never forced into a building footprint
- 77001024 Burlington Northern Depot — status unmatched, held: unmatched: Burlington Northern Depot Removed from NRHP, no model
- 82001311 Casselton Commercial Historic District — status unmatched, held: district: Casselton Commercial Historic District census only, never forced into a building footprint
- 83001929 Fargo South Residential District — status unmatched, held: district: Fargo South Residential District census only, never forced into a building footprint
- 83004064 Downtown Fargo District — status unmatched, held: district: Downtown Fargo District census only, never forced into a building footprint
- 86003261 North Dakota State University District — status unmatched, held: district: North Dakota State University District census only, never forced into a building footprint
- 86003737 North Side Fargo Builder's Residential Historic District — status unmatched, held: district: North Side Fargo Builder's Residential Historic District census only, never forced into a building footprint
- 86003739 North Side Fargo High Style Residential Historic District — status unmatched, held: district: North Side Fargo High Style Residential Historic District census only, never forced into a building footprint
- 90001749 Great Northern Freight Warehouse — status unmatched, held: unmatched: Great Northern Freight Warehouse Removed from NRHP, no model
- 91001474 Research Plot 2 — status unmatched, held: site tier S: Research Plot 2 census only, never forced into a building footprint
- 91001475 Research Plot 30 — status unmatched, held: site tier S: Research Plot 30 census only, never forced into a building footprint
