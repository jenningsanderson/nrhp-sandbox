# Nez Perce County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-nez-perce-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 28 · sculpt scripts: 23 · packages built: 23 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 28, "finished": 8, "held": 15, "queued": 0, "unmatched": 5, "publishableRefs": 8}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [07000090](07000090/README.md) | Children's Home Finding and Aid Society of North Idaho | Lewiston | `0cd656b9-ffbf-41d9-b8b5-7dc6d949fc92` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/4/2 = 3.20'}] |
| [100002548](100002548/README.md) | Carnegie Library | Lewiston | `7cf9bcb4-58a7-41d0-8b28-17cdb1b0237f` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/4 = 3.40'}, {'label': 'Final', 'scores': '3/4/3/3/4 = 3.40'}] |
| [73000687](73000687/README.md) | Lewiston Depot | Lewiston | `4e45985f-a585-457c-82b0-915a94edf51f` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}, {'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [78001083](78001083/README.md) | First Christian Church | Lewiston | `21e87aa6-e5c9-4779-b5f3-3b1fd328de84` | finished | PASS | 3.8 |
| [78001084](78001084/README.md) | Kettenbach, Henry C., House | Lewiston | `c0026db5-fa95-40e5-9904-656816f3a087` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/3/2 = 3.00'}] |
| [78001085](78001085/README.md) | Nave Apartments | Lewiston | `e3c9e800-4667-4485-a55d-400520b5dbb4` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/3/3 = 3.40'}, {'label': 'Final', 'scores': '4/3/4/3/3 = 3.40'}] |
| [78001087](78001087/README.md) | St. Stanislaus Catholic Church | Lewiston | `07970f67-80c6-4662-93d6-28db889125ea` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/4 = 3.40'}, {'label': 'Final', 'scores': '3/4/3/3/4 = 3.40'}] |
| [78001088](78001088/README.md) | Twenty-One Ranchhouse | Lewiston | `98a5c817-2d51-47ff-9f96-734f4cf11c4c` | finished | PASS | 3.6 |
| [79000802](79000802/README.md) | Lewiston Methodist Church | Lewiston | `fea46392-1871-4808-882b-474c72d36df3` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/3/4 = 3.40'}, {'label': 'Final', 'scores': '3/3/4/3/4 = 3.40'}] |
| [80001331](80001331/README.md) | First Lapwai Bank | Lapwai | `22f2bc6d-7fef-4fde-ae4a-ca33643d55ea` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/1 = 2.80'}] |
| [80001332](80001332/README.md) | First Presbyterian Church | Lapwai | `b534dc52-da30-475e-b84b-69ff6c5e0613` | finished | PASS | 3.6 |
| [82000354](82000354/README.md) | Idaho Grocery Warehouse and Annex | Lewiston | `0827ca96-86b8-4f63-a0a8-353080cfe4b8` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/2 = 3.00'}, {'label': 'Final', 'scores': '3/4/3/4/2 = 3.20'}] |
| [82000355](82000355/README.md) | Lewiston City Hall | Lewiston | `8d2f8814-69ce-4e65-a7a7-00c39949ce1a` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/2/2 = 2.80'}, {'label': 'Final', 'scores': '3/4/3/3/2 = 3.00'}] |
| [82002513](82002513/README.md) | Garfield School | Lewiston | `385626f5-5dd8-4227-8b4a-71d8da2f5de8` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/4/2 = 3.40'}] |
| [86001261](86001261/README.md) | Breier Building | Lewiston | `58bcf038-b035-43a6-8be1-1b8892e6a169` | finished | PASS | 3.6 |
| [86002158](86002158/README.md) | American Women's League Chapter House | Peck | `3014a863-861a-49a5-9d57-02d658e24b2a` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}] |
| [92000419](92000419/README.md) | Thompson, Gaylord, House | Lewiston | `9171e150-ca4d-42bb-b24d-1fe7e5fad955` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/3/4 = 3.60'}] |
| [92001413](92001413/README.md) | McLaren, William and Elizabeth, House | Lewiston | `0f6386d5-a9c5-40e6-9563-42c570ceb20e` | finished | PASS | 4.0 |
| [94001362](94001362/README.md) | Wyatt, W. R. and Louisa E., House | Lewiston | `f330ecb7-2e68-4f89-9ca3-4eabb8375766` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/4 = 3.40'}] |
| [94001364](94001364/README.md) | Tamblyn, Agnes M., House | Lewiston | `92afcf4e-8c8f-4dfd-95b3-d5b44fcdbc3f` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}] |
| [94001365](94001365/README.md) | Hester, Patrick J. and Lydia, House | Lewiston | `625b9018-6666-4b37-8147-bc2542f63e60` | finished | PASS | 4.0 |
| [94001366](94001366/README.md) | Asposas, James, House | Lewiston | `d3070360-5117-4683-b891-5fcba5c5ae08` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [94001367](94001367/README.md) | Booth, Frank, House | Lewiston | `9dca0427-928b-48ac-b781-d52d0d8bb118` | finished | PASS | 3.8 |

## Census refs without a sculpt script yet

- 100012324 Clearwater River Camas Prairie Railroad Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 75000637 Lewiston Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83000288 Lewiston Vineyards Gates — status unmatched, held: structure: tier S, never forced into a building footprint
- 84003852 Lewiston Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 89001001 JEAN (steamboat) — status unmatched, held: structure: tier S, never forced into a building footprint
