# Washington County, Vermont — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `vermont-washington-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 75 · sculpt scripts: 38 · packages built: 38 · package failures: 0 · census refs without sculpt: 37
- Index counts: `{"entries": 75, "finished": 1, "held": 37, "queued": 0, "unmatched": 37, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02000413](02000413/README.md) | Jones Brothers Granite Shed | Barre | `520a2dc4-81ee-475c-b733-c6b7e668a1d8` | held | HELD | [{'label': 'Blind', 'scores': '2.5 / 2.5 / 2.5 / 3 / 3 (massing/openings/features/materials/footprint), mean 2.7'}] |
| [03001166](03001166/README.md) | Union Co-operative Store Bakery | Barre | `8a70d909-33d9-4837-84f3-e39a88c4a674` | held | HELD | [{'label': 'Blind', 'scores': '2.5 / 2.5 / 2.5 / 2 / 3.5 (massing/openings/features/materials/footprint), mean 2.6'}] |
| [05001234](05001234/README.md) | Worcester Town Hall | Worcester | `0177b5f7-b5d8-4551-9af0-1db3a4dd3ece` | held | HELD | [{'label': 'Blind', 'scores': '3 / 2.5 / 2.5 / 2.5 / 2.5 (massing/openings/features/materials/footprint), mean 2.6'}] |
| [05001235](05001235/README.md) | Worcester Village School | Worcester | `a4f54d86-ee1d-41d4-a722-8d891e5d053f` | held | HELD | [{'label': 'Blind', 'scores': '3 / 2.5 / 2.5 / 2.5 / 2.5 (massing/openings/features/materials/footprint), mean 2.6'}] |
| [05001422](05001422/README.md) | National Clothespin Factory | Montpelier | `ed041d31-d7d1-4032-9db5-8724899ea4c0` | held | HELD | [{'label': 'Blind', 'scores': '3 / 2.5 / 2.5 / 2.5 / 3 (massing/openings/features/materials/footprint), mean 2.7'}] |
| [07000160](07000160/README.md) | Scampini Block | Barre | `349d210a-899e-4859-bffa-66b0bbf0643a` | held | HELD | [{'label': 'Blind', 'scores': '2.5 / 2 / 2 / 2 / 2.5 (massing/openings/features/materials/footprint), mean 2.2'}] |
| [100005433](100005433/README.md) | Reynolds House | Barre | `3af99d33-8c97-4cdb-8f46-ad3c465eeeb7` | held | HELD | [{'label': 'Blind', 'scores': '3 / 2.5 / 3 / 2.5 / 3 (massing/openings/features/materials/footprint), mean 2.8'}] |
| [100005618](100005618/README.md) | East Calais General Store | Calais | `7e062e86-3719-43d0-bff4-f3e7c2978027` | held | HELD | [{'label': 'Blind', 'scores': '2.5 / 2 / 2 / 2.5 / 3 (massing/openings/features/materials/footprint), mean 2.4'}] |
| [100009035](100009035/README.md) | Wiswell House | Cabot | `f859a543-19dd-4388-a547-7059ac4e3d78` | held | HELD | [{'label': 'Blind', 'scores': '2.5 / 2.5 / 2.5 / 2 / 3 (massing/openings/features/materials/footprint), mean 2.5'}] |
| [100010436](100010436/README.md) | Northfield Graded School | Northfield | `ab2c8bf2-42d9-4f70-8d99-b8879f53a086` | held | HELD | [{'label': 'Blind', 'scores': '3 / 2.5 / 2 / 2 / 3.5 (massing/openings/features/materials/footprint), mean 2.6'}] |
| [100010824](100010824/README.md) | Trow & Holden Stone Tool Manufacturing Complex | Barre City | `6d52f2ef-6049-4101-b28d-ea176c777cf7` | held | HELD | [{'label': 'Blind', 'scores': '2.5 / 2.5 / 2 / 2 / 2.5 (massing/openings/features/materials/footprint), mean 2.3'}] |
| [100012475](100012475/README.md) | Ward 5 School | Barre City | `dc69735e-b832-499a-818f-34cdf9b3a30e` | held | HELD | [{'label': 'Blind', 'scores': '3 / 2.5 / 2 / 2 / 3.5 (massing/openings/features/materials/footprint), mean 2.6'}] |
| [11000704](11000704/README.md) | Smith, E.L., Roundhouse Granite Shed | Barre | `d8865e73-54ae-4284-821e-cc144445593e` | held | HELD | [{'label': 'Blind', 'scores': '3.5 / 3 / 3 / 3 / 3 (massing/openings/features/materials/footprint), mean 3.1'}] |
| [11000714](11000714/README.md) | Beck and Beck Granite Shed | Barre | `cbe7e036-6206-4e0d-ac50-0fe82d77371a` | held | HELD | [{'label': 'Blind', 'scores': '2.5 / 2.5 / 2.5 / 2.5 / 2.5 (massing/openings/features/materials/footprint), mean 2.5'}] |
| [15000582](15000582/README.md) | Jones-Pestle Farmstead | Waitsfield | `2ae714a5-e3c3-4dd5-aa5a-c42c55510f4b` | held | HELD | [{'label': 'Blind', 'scores': '3 / 2.5 / 2.5 / 3 / 3.5 (massing/openings/features/materials/footprint), mean 2.9'}] |
| [15000961](15000961/README.md) | Aldrich Public Library | Barre | `caea293c-e17b-458b-9e72-7ee4fd55d942` | held | HELD | [{'label': 'Blind', 'scores': '2.5 / 2.5 / 2.5 / 3 / 3 (massing/openings/features/materials/footprint), mean 2.7'}] |
| [70000739](70000739/README.md) | Vermont Statehouse | Montpelier | `62752887-90b5-43a2-8458-0a166b6da608` | held | HELD | [{'label': 'Blind', 'scores': '3 / 2.5 / 3 / 2.5 / 2.5 (massing/openings/features/materials/footprint), mean 2.7'}] |
| [73000198](73000198/README.md) | Barre City Hall and Opera House | Barre | `a69cd7bb-cd6b-43f7-b032-5f5c02822639` | held | HELD | [{'label': 'Blind', 'scores': '3 / 2.5 / 2 / 2 / 3 (massing/openings/features/materials/footprint), mean 2.5'}] |
| [73000200](73000200/README.md) | Old West Church | Calais | `db943af6-0811-410f-ba77-f95d64f38393` | held | HELD | [{'label': 'Blind', 'scores': '3 / 2.5 / 2.5 / 2.5 / 2.5 (massing/openings/features/materials/footprint), mean 2.6'}] |
| [74000259](74000259/README.md) | Athenwood and Thomas W. Wood Studio | Montpelier | `3727fef2-cf80-4c08-a247-12a9b4674e64` | held | HELD | 2.7 |
| [75000145](75000145/README.md) | Central Vermont Railway Depot | Northfield | `88a22d7a-1bb4-405a-9d90-a8b3f4e36e02` | held | HELD | 3.0 |
| [75000146](75000146/README.md) | College Hall | Montpelier | `b72a3818-e81c-4fca-aa13-97801bd15221` | held | HELD | 3.4 |
| [75000147](75000147/README.md) | Italian Baptist Church | Barre | `e579803b-e214-4298-9f8f-ff628c561bd8` | held | HELD | 2.8 |
| [75000148](75000148/README.md) | Wheelock Law Office | Barre City | `0f720ddf-a571-4c89-a47b-6467d424f66d` | held | HELD | 2.9 |
| [78000245](78000245/README.md) | Green Mountain Seminary | Waterbury Center | `9d85f907-b8ae-4ac5-aaca-cc196d5e8c98` | held | HELD | 3.0 |
| [78000247](78000247/README.md) | Nichols House | East Barre | `0094e49c-aaf4-48e0-8113-5711341764ac` | held | HELD | 2.6 |
| [78000248](78000248/README.md) | Twing, Joshua, Gristmill | Barre | `b3111253-f8a4-4e8b-8a12-3c00547e92bd` | held | HELD | 3.0 |
| [78000251](78000251/README.md) | Waterbury Center Methodist Church | Waterbury Center | `2603ecd7-5328-4542-af9f-6780bbd8967f` | held | HELD | 3.0 |
| [79000228](79000228/README.md) | Colby Mansion | Waterbury | `07f1f327-5c78-45ba-82be-422f8b842479` | held | HELD | 3.0 |
| [80000341](80000341/README.md) | East Village Meetinghouse | East Montpelier | `2f340536-f269-4b38-ac37-0eea89e29702` | held | HELD | 3.1 |
| [80000342](80000342/README.md) | Union Meetinghouse | East Montpelier | `60ccd562-40ed-44a7-8cb8-7c83666ac9b7` | held | HELD | 3.0 |
| [83003222](83003222/README.md) | Mayo Building | Northfield | `4cf897f3-8e9e-4d86-a29a-587d39f09f01` | held | HELD | 3.3 |
| [83004229](83004229/README.md) | Allenwood Farm | Plainfield | `c1a26c3b-b3e2-4e4a-a4ec-0776a6292b1e` | held | HELD | 3.0 |
| [84000741](84000741/README.md) | Gale-Bancroft House | Plainfield | `5d0904c4-a29f-4eb5-b114-b874e39c5b17` | held | HELD | 2.9 |
| [88002058](88002058/README.md) | Joslin Farm | Waitsfield | `f998f75d-c778-4e4f-836f-300df2d5bebd` | held | HELD | 2.8 |
| [95000176](95000176/README.md) | Leonard, Chauncey B. House | Berlin | `65335a27-cc48-4d23-bcc4-001f40650b11` | held | HELD | 3.0 |
| [95000296](95000296/README.md) | Woodbury Town Hall | Woodbury | `3fa68b7a-2148-4fab-a05f-1b904bcdf45c` | held | HELD | 3.2 |
| [98001267](98001267/README.md) | Socialist Labor Party Hall | Barre City | `6832a0f8-72c5-4ca6-a3eb-3e615bdc9861` | finished | HELD | 3.5 |

## Census refs without a sculpt script yet

- 01001227 Waitsfield Common Historic District — status unmatched, held: district: Waitsfield Common Historic District, 7 contributing buildings; district-contributing models later, not forced into one footprint
- 05000037 Wood, Theodore, House — status unmatched, held: building unmatched tier A: Theodore Wood House, 3-story Second Empire farmhouse; nearest candidate 200.7m, no defensible footprint in extract, not forced
- 05001523 Bridge No. 27 — status unmatched, held: structure: tier S, Bridge No. 27; never forced into a building footprint
- 06000534 Kents Corner Historic District Boundary Increase — status unmatched, held: district: Kents Corner Historic District Boundary Increase, 41 contributing buildings; district-contributing models later, not forced into one footprint
- 06000703 Bridge 31 — status unmatched, held: structure: tier S, Bridge 31; never forced into a building footprint
- 100005024 Center Road Culvert — status unmatched, held: structure: tier S, Center Road Culvert; never forced into a building footprint
- 10000772 North Calais Village Historic District — status unmatched, held: district: North Calais Village Historic District, 16 contributing buildings; district-contributing models later, not forced into one footprint
- 100008954 Adamant Village Historic District — status unmatched, held: district: Adamant Village Historic District, 16 contributing buildings; district-contributing models later, not forced into one footprint
- 16000765 Vermont State Hospital Historic District — status unmatched, held: district: Vermont State Hospital Historic District, 0 contributing buildings; district-contributing models later, not forced into one footprint
- 16000919 Lareau Farmstead — status unmatched, held: building unmatched tier A: Lareau Farmstead; candidates 177-245m from NRHP point with no polygon-overlap evidence, farmhouse footprint not defensibly separable, not forced
- 73000199 Kents Corner Historic District — status unmatched, held: district: Kents Corner Historic District, 2 contributing buildings; district-contributing models later, not forced into one footprint
- 74000260 Coburn Covered Bridge — status unmatched, held: structure: tier S, Coburn Covered Bridge; never forced into a building footprint
- 74000261 Great Eddy Covered Bridge — status unmatched, held: structure: tier S, Great Eddy Covered Bridge; never forced into a building footprint
- 74000262 Lower Cox Brook Covered Bridge — status unmatched, held: structure: tier S, Lower Cox Brook Covered Bridge; never forced into a building footprint
- 74000263 Northfield Falls Covered Bridge — status unmatched, held: structure: tier S, Northfield Falls Covered Bridge; never forced into a building footprint
- 74000264 Pine Brook Covered Bridge — status unmatched, held: structure: tier S, Pine Brook Covered Bridge; never forced into a building footprint
- 74000265 Slaughterhouse Covered Bridge — status unmatched, held: structure: tier S, Slaughterhouse Covered Bridge; never forced into a building footprint
- 74000266 Stony Brook Covered Bridge — status unmatched, held: structure: tier S, Stony Brook Covered Bridge; never forced into a building footprint
- 74000267 Upper Cox Brook Covered Bridge — status unmatched, held: structure: tier S, Upper Cox Brook Covered Bridge; never forced into a building footprint
- 74000269 Warren Covered Bridge — status unmatched, held: structure: tier S, Warren Covered Bridge; never forced into a building footprint
- 74000358 Martin Covered Bridge — status unmatched, held: structure: tier S, Martin Covered Bridge; never forced into a building footprint
- 77000102 Old Red Mill — status unmatched, held: building unmatched tier A: Old Red Mill; nearest candidate 215.5m, no defensible footprint, not forced
- 78000246 Montpelier Historic District — status unmatched, held: district: Montpelier Historic District, 455 contributing buildings; district-contributing models later, not forced into one footprint
- 78000249 Waterbury Village Historic District — status unmatched, held: district: Waterbury Village Historic District, 189 contributing buildings; district-contributing models later, not forced into one footprint
- 79000227 Barre Downtown Historic District — status unmatched, held: district: Barre Downtown Historic District, 37 contributing buildings; district-contributing models later, not forced into one footprint
- 79000229 Mill Village Historic District — status unmatched, held: district: Mill Village Historic District, 16 contributing buildings; district-contributing models later, not forced into one footprint
- 83003223 Plainfield Village Historic District — status unmatched, held: district: Plainfield Village Historic District, 74 contributing buildings; district-contributing models later, not forced into one footprint
- 83003224 Waitsfield Village Historic District — status unmatched, held: district: Waitsfield Village Historic District, 57 contributing buildings; district-contributing models later, not forced into one footprint
- 89000248 Montpelier Historic District (Boundary Increase) — status unmatched, held: district: Montpelier Historic District (Boundary Increase), 18 contributing buildings; district-contributing models later, not forced into one footprint
- 90001454 Currier Park Historic District — status unmatched, held: district: Currier Park Historic District, 48 contributing buildings; district-contributing models later, not forced into one footprint
- 91001610 Middlesex--Winooski River Bridge — status unmatched, held: structure: tier S, Middlesex--Winooski River Bridge; never forced into a building footprint
- 92001532 Warren Village Historic District — status unmatched, held: district: Warren Village Historic District, 74 contributing buildings; district-contributing models later, not forced into one footprint
- 93001008 Woodbury Graded School — status unmatched, held: building unmatched tier A: Woodbury Graded School; NRHP point erroneously falls in Barre (44.2019,-72.5126) inside Ward 5 School footprint dc69735e - duplicate-GERS claim rejected; no candidate at true Woodbury VT14 location in extract, not forced
- 94000177 Roxbury Fish Hatchery — status unmatched, held: district: Roxbury Fish Hatchery, 5 contributing buildings; district-contributing models later, not forced into one footprint
- 94000836 Mad River Valley Rural Historic District — status unmatched, held: district: Mad River Valley Rural Historic District, 85 contributing buildings; district-contributing models later, not forced into one footprint
- 95001556 McLaughlin Farm — status unmatched, held: district: McLaughlin Farm, 4 contributing buildings; district-contributing models later, not forced into one footprint
- 96000253 Goddard College Greatwood Campus — status unmatched, held: district: Goddard College Greatwood Campus, 11 contributing buildings; district-contributing models later, not forced into one footprint
