# Kent County, Delaware — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `delaware-kent-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 136 · sculpt scripts: 67 · packages built: 67 · package failures: 0 · census refs without sculpt: 69
- Index counts: `{"entries": 136, "finished": 41, "held": 26, "queued": 0, "unmatched": 69, "publishableRefs": 41}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100009680](100009680/README.md) | Vincelette Futuro House | Houston | `7fc07c7a-f8d2-4034-a0cf-db0ddaf923b9` | finished | PASS | [{'label': 'Final', 'scores': '4.5/4.0/3.5/4.5/5.0 = 4.4'}] |
| [14000825](14000825/README.md) | St. Stephen's P.E. Church | Harrington | `3d9b86b6-d49d-4b8a-a161-254ea6c8f550` | finished | PASS | [{'label': 'Final', 'scores': '4.0/3.5/4.0/4.0/3.5 = 3.8'}] |
| [16000726](16000726/README.md) | St. Paul A.M.E. Church | Harrington | `93220153-37dd-4df7-b199-66736aede81d` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.5/3.5/4.0/2.0 = 3.2'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4.0/2.5 = 3.4'}] |
| [70000170](70000170/README.md) | Aspendale | Kenton | `da6d15dc-c8cf-4b11-be74-85c369c9765f` | finished | PASS | [{'label': 'Final', 'scores': '4.0/2.5/3.5/3.5/4.0 = 3.50'}, {'label': 'Re-Judge', 'scores': '4.0/4.0/4.0/4.0/4.0 = 4.0'}] |
| [71000218](71000218/README.md) | Loockerman Hall | Dover | `c29577ac-0164-4cec-b857-3a0cd53c1645` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.0/3.5/3.5 = 3.30'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.5'}] |
| [71000219](71000219/README.md) | Old Statehouse | Dover | `e944c6b1-5854-4b54-bfd7-7b803b203862` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.5/2.5/3.5/4.0 = 3.3'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/4.0 = 3.6'}] |
| [71000221](71000221/README.md) | Matthew Lowber House | Magnolia | `e9d1ab92-6a70-4fa4-841d-2e3c23c9bb4a` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.5/3.0/3.5/2.0 = 3.0'}, {'label': 'Re-Judge', 'scores': '3.5/4.0/3.5/3.5/2.5 = 3.5'}] |
| [71000222](71000222/README.md) | Parson Thorne Mansion | Milford | `4a5401c9-fe76-4f4c-9734-22b9b105b85d` | finished | PASS | [{'label': 'Final', 'scores': '4.5/3.5/3.5/3.5/4.5 = 3.9'}] |
| [71000223](71000223/README.md) | Belmont Hall | Smyrna | `02de0638-be58-4119-999f-ce4fe8d3206f` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.5/3.0/3.5/3.0 = 3.2'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.0 = 3.5'}] |
| [72000279](72000279/README.md) | Governor's House | Dover | `b58f40b3-b788-4124-b394-37bd696555a8` | finished | PASS | [{'label': 'Final', 'scores': '2.5/3.5/3.5/4.0/2.5 = 3.2'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/4.0/4.0/3.0 = 3.6'}] |
| [72000280](72000280/README.md) | Town Point | Dover | `6916ee3e-a1f3-462b-9cb5-90c950462a9a` | finished | PASS | [{'label': 'Final', 'scores': '4.5/4.0/3.5/4.0/4.5 = 4.1'}] |
| [72000281](72000281/README.md) | Barratt's Chapel | Frederica | `1edb9942-51fa-4575-87ab-14edbd470dc7` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.5/4.0/3.5/3.5 = 3.90'}] |
| [73000487](73000487/README.md) | Eden Hill | Dover | `eb700c2d-0076-4060-b43a-b613a88b5249` | finished | PASS | [{'label': 'Final', 'scores': '3.0/4.0/3.5/3.5/3.0 = 3.40'}, {'label': 'Re-Judge', 'scores': '3.5/4.0/3.5/3.5/3.0 = 3.50'}] |
| [73000490](73000490/README.md) | Tyn Head Court | Dover | `88753ecc-3f54-4185-b5c5-121105fec8ac` | finished | PASS | [{'label': 'Final', 'scores': '3.5/2.5/3.0/4.0/3.5 = 3.3'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4.0/3.5 = 3.6'}] |
| [73000491](73000491/README.md) | Tharp House | Farmington | `0570f985-0e34-4a89-b881-c38ed415d65a` | held | HELD | [{'label': 'Final', 'scores': '3.5/4.0/3.5/3.5/2.5 = 3.4'}, {'label': 'Re-Judge', 'scores': '3.5/4.0/3.5/3.5/2.5 = 3.4'}] |
| [73000494](73000494/README.md) | Mordington | Frederica | `20d69d9f-9051-46eb-b106-ce055a49569c` | finished | PASS | [{'label': 'Final', 'scores': '2.5/3.5/3.0/4.0/2.5 = 3.1'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4.0/3.0 = 3.6'}] |
| [73000495](73000495/README.md) | Cooper House | Kenton | `f4be2153-fabd-4032-b389-7f9cf922559e` | held | HELD | [{'label': 'Final', 'scores': '2.5/3.5/3.0/3.5/2.5 = 3.0'}, {'label': 'Re-Judge', 'scores': '3.0/3.5/3.5/3.5/3.0 = 3.3'}] |
| [73000496](73000496/README.md) | Ruth Mansion House | Leipsic | `ea6c33e0-becf-492e-9f44-00aea9f84e24` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.0 = 3.40'}, {'label': 'Re-Judge', 'scores': '3.5/4.0/3.5/3.5/3.0 = 3.50'}] |
| [73000498](73000498/README.md) | Wheel of Fortune | Leipsic | `4f461967-d308-4662-bf8d-e0b1fd38af01` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.5/3.0/3.5/2.5 = 3.10'}, {'label': 'Re-Judge', 'scores': '3.5/4.0/3.5/3.5/2.5 = 3.40'}] |
| [73000499](73000499/README.md) | Old Stone Tavern | Little Creek | `8ba4d7fe-d918-4c26-a94b-e723bf013467` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.5/3.0/3.5/3.0 = 3.2'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.0 = 3.4'}] |
| [73000502](73000502/README.md) | Christ Church | Milford | `507cca7f-be61-475f-bf19-32c032c9ec65` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.5/3.5/3.5/2.5 = 3.2'}, {'label': 'Re-Judge', 'scores': '3.5/4.0/3.5/3.5/2.5 = 3.40'}] |
| [73000504](73000504/README.md) | Ivy Dale Farm | Smyrna | `5565eacf-8ddd-4fb7-8c4e-e370389796c9` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.5/3.5/3.5/2.0 = 3.1'}, {'label': 'Re-Judge', 'scores': '3.5/4.0/3.5/3.5/2.5 = 3.4'}] |
| [73000505](73000505/README.md) | Thomas Sutton House | Woodland Beach | `9e1ae216-1d31-43ba-b4fa-8e435e783d19` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/4.0/3.5/3.5 = 3.80'}] |
| [74000596](74000596/README.md) | Brecknock | Camden | `b3ff8409-eb9b-40b8-9cd2-2c799454d838` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.0/3.0/3.0/3.5 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.0/3.5 = 3.40'}] |
| [78000888](78000888/README.md) | Cherbourg Round Barn | Little Creek | `af226fb4-d78f-4331-a604-f7f72082360d` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.0/3.5/4.5 = 3.5'}] |
| [78000890](78000890/README.md) | Bank House | Milford | `d7dfa98b-99ff-4bce-aae4-713c8d52c46a` | finished | PASS | [{'label': 'Final', 'scores': '4.0/3.5/4.0/3.5/3.5 = 3.7'}] |
| [80000931](80000931/README.md) | Wyoming Railroad Station | Wyoming | `49d94892-f495-480c-b865-ddd2e5796db8` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.5/2.5/4.0/2.5 = 3.1'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4.0/3.0 = 3.50'}] |
| [81000191](81000191/README.md) | Felton Railroad Station | Felton | `c3425f33-06b0-4653-9ece-0bd4be77d0e8` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.5/3.0/3.5/2.5 = 3.1'}, {'label': 'Re-Judge', 'scores': '4.0/3.5/3.5/3.5/2.5 = 3.4'}] |
| [82001022](82001022/README.md) | Moore House | Smyrna | `e39339da-3a27-4b85-b60a-d70ddc1516ca` | held | HELD | [{'label': 'Final', 'scores': '2.5/3.0/3.5/3.5/2.0 = 2.9'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.3'}] |
| [82001023](82001023/README.md) | Byrd's AME Church | Clayton | `3ea3da8d-e140-4245-8f65-092105c247fe` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [82001027](82001027/README.md) | Peterson and Mustard's Hermitage Farm | Smyrna | `b11b41fd-9eac-4358-88a7-a3594aa8f51f` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.5/3.0/3.5/4.0 = 3.4'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/4.0 = 3.6'}] |
| [82001862](82001862/README.md) | George Farmhouse | Smyrna | `7c045d4c-5f19-433e-b93d-3551175b47f7` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.0/3.0/3.5/3.0 = 3.2'}, {'label': 'Re-Judge', 'scores': '3.5/3.0/3.5/3.5/3.0 = 3.4'}] |
| [82002315](82002315/README.md) | Sipple House | Leipsic | `1ad8d2c2-b64d-4687-889c-867e69f18fb1` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/3.5/3.5/4.0 = 3.8'}] |
| [82002316](82002316/README.md) | Little Creek Methodist Church | Little Creek | `e3f5d77b-2ac0-4707-9de3-d688cce60b00` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.5/3.5/4.0/2.5 = 3.3'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4.0/2.5 = 3.4'}] |
| [82002317](82002317/README.md) | Elizabeth Stubbs House | Little Creek | `135283b9-2d81-4675-a410-c51f9f6e911d` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.5/3.0/3.5/3.5 = 3.3'}, {'label': 'Re-Judge', 'scores': '3.5/3.0/3.0/3.5/3.5 = 3.4'}] |
| [82002318](82002318/README.md) | Jonathan Woodley House | Little Creek | `d7b07bf0-83d3-452a-a70c-9c1c354843a2` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.5/3.5/4.0/2.5 = 3.30'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4.0/3.0 = 3.5'}] |
| [82002321](82002321/README.md) | Peter Lofland House | Milford | `352be199-0442-483f-a457-cf2010f324bc` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.5/3.5/3.5/3.5 = 3.4'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.5'}] |
| [82002322](82002322/README.md) | Milford New Century Club | Milford | `685d6534-89c7-4f7a-980e-d6551b9a10b0` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/2.5/3.0/2.5 = 3.1'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.0/3.5/3.0 = 3.3'}] |
| [82002323](82002323/README.md) | Gov. William T. Watson Mansion | Milford | `fb23bc1f-bbc3-4f3c-99b5-3806cd4c14ca` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/4.0/3.0 = 3.5'}] |
| [83001349](83001349/README.md) | Jefferson Lewis House | Kenton | `793d32cd-85fd-4569-b058-16178f61b29e` | finished | PASS | [{'label': 'Final', 'scores': '2.5/3.5/3.5/4.0/2.5 = 3.2'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4.0/3.0 = 3.5'}] |
| [83001350](83001350/README.md) | Poinsett House | Kenton | `cac535b7-d273-4eb0-8e32-76e08403e323` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.0/3.5/2.5/3.0 = 3.1'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.0 = 3.4'}] |
| [83001351](83001351/README.md) | Reed House | Leipsic | `2b782324-cf8b-405a-983d-cc1afdc90aa6` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.5/2.5/3.0/3.5 = 3.10'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/4.0/3.5/3.5 = 3.6'}] |
| [83001352](83001352/README.md) | Rawley House | Leipsic | `1e8115aa-b210-4855-8e26-16ba29121f5a` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.0/3.5/4.0 = 3.5'}] |
| [83001353](83001353/README.md) | McClary House | Leipsic | `c078ee95-6151-4161-84f7-815bdb906e54` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.0/3.5/3.0 = 3.3'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.0 = 3.4'}] |
| [83001354](83001354/README.md) | James McColley House | Milford | `af97acef-3b8f-40e4-8e1a-ea693a1217c6` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.0/3.0/2.5 = 3.1'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.3'}] |
| [83001362](83001362/README.md) | J. F. Betz House | Kenton | `891bdc1a-364d-41e1-bbad-44294b6f0872` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.0/3.5/3.0 = 3.3'}, {'label': 'Re-Judge', 'scores': '4.0/3.5/3.5/3.5/3.0 = 3.6'}] |
| [83001363](83001363/README.md) | Benjamin Blackiston House | Kenton | `f468d5b7-85fb-4496-8b40-2944dbf879c3` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.0/3.0/3.0/3.0 = 3.1'}, {'label': 'Re-Judge', 'scores': '3.5/3.0/3.0/3.5/3.0 = 3.2'}] |
| [83001364](83001364/README.md) | W. D. Burrows House | Kenton | `374a2215-6ed1-43fd-be38-96a29fc4d5bb` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.0/3.5/3.0 = 3.30'}, {'label': 'Re-Judge', 'scores': '4.0/3.5/3.5/3.5/3.5 = 3.6'}] |
| [83001366](83001366/README.md) | Thomas Davis House | Kenton | `deb64add-9534-4676-8c96-3c7fc67e1663` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.0/3.0/3.5/2.0 = 2.9'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.0 = 3.2'}] |
| [83001368](83001368/README.md) | N. C. Downs House | Kenton | `e4ce10c4-fb91-4e64-8b79-1a1624bcb181` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.0/2.5/3.0 = 3.1'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.0 = 3.5'}] |
| [83001373](83001373/README.md) | Alfred L. Hudson House | Kenton | `0c7b9269-f9a3-4912-9b41-99c7af6ecd91` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/4.0/3.5 = 3.6'}] |
| [83001376](83001376/README.md) | Kenton Post Office | Kenton | `3c085201-1cdc-4f1e-80ba-cb6f5f3df60e` | held | HELD | [{'label': 'Final', 'scores': '2.5/3.5/3.0/3.5/2.5 = 3.0'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.3'}] |
| [83001377](83001377/README.md) | Laws, Alexander, House | Leipsic | `d5583490-c0ed-4f71-ac6e-131480519238` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.0/3.5/3.5 = 3.3'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.5'}] |
| [83001380](83001380/README.md) | Mill House | Milford | `4e7aecdc-5035-4a7a-8ed8-82f81d175454` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.0/3.0/3.0/3.0 = 3.1'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.0 = 3.4'}] |
| [83001381](83001381/README.md) | Old Fire House | Milford | `fbdfe2fc-f9ce-4b27-aa34-f46c2915b839` | held | HELD | [{'label': 'Final', 'scores': '2.5/3.0/3.0/3.5/3.0 = 3.0'}, {'label': 'Re-Judge', 'scores': '3.0/3.5/3.5/3.5/2.5 = 3.2'}] |
| [83001382](83001382/README.md) | Williams, James, House | Kenton | `bac331a9-f4f1-4a57-9a29-b101608bc880` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.0/3.5/3.5 = 3.4'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.5'}] |
| [83001383](83001383/README.md) | Wright-Carry House | Kenton | `2fba306f-b136-47fe-aa9f-e9e819e4e490` | held | HELD | [{'label': 'Final', 'scores': '2.5/3.0/3.0/3.5/3.0 = 3.0'}, {'label': 'Re-Judge', 'scores': '3.5/3.0/3.5/3.5/3.0 = 3.3'}] |
| [83003505](83003505/README.md) | Cummins, Timothy, House | Smyrna | `5eb70364-a068-4823-a691-ecdc4c06a77b` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3.5/3.5/3.5 = 3.7'}] |
| [83003506](83003506/README.md) | Short's Landing Hotel Complex | Smyrna | `f3cd1158-f3de-4dcb-a505-352fa0fd9a49` | finished | PASS | [{'label': 'Final', 'scores': '3/3.5/3.5/3.5/3.5 = 3.4'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.5'}] |
| [83003507](83003507/README.md) | Voshell, John M., House | Smyrna | `3290838a-0a3e-4bf1-b090-2156b25a1dcc` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4.0/3.5/3.5/3.0 = 3.5'}] |
| [84000269](84000269/README.md) | Mifflin-Marim Agricultural Complex | Dover | `6e11c64b-e2b6-4f21-9828-4942ee02f977` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4.0/3.5/4.0/3.5 = 3.7'}] |
| [86003066](86003066/README.md) | Clayton Railroad Station | Clayton | `609a278a-7d4c-47d3-bb36-d422eb9abe54` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.0/4.0/4.5 = 3.6'}] |
| [88001443](88001443/README.md) | Palmer Home | Dover | `d4aa2aed-133c-41ac-88c7-2ff97bf4a5cd` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.0/3.5/3.5 = 3.4'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.5'}] |
| [90001069](90001069/README.md) | Coursey, Thomas B., House | Felton | `80ec815f-2adf-481b-adb2-5a13ef4f5c8f` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.5/4.0/3.5 = 3.5'}] |
| [90001070](90001070/README.md) | Saxton United Methodist Church | Bowers | `2f900229-48fd-4841-9e6c-2eced41e1126` | held | HELD | [{'label': 'Final', 'scores': '3.5/4.0/3.0/3.5/2.5 = 3.3'}, {'label': 'Re-Judge', 'scores': '4.0/4.0/3.5/3.5/2.5 = 3.5'}] |
| [94001388](94001388/README.md) | Zion African Methodist Episcopal Church | Camden | `c1be58f6-f72b-40ca-b8ef-62d8d463a627` | finished | PASS | [{'label': 'Final', 'scores': '4/3.5/3.5/4/4 = 3.8'}] |
| [96000107](96000107/README.md) | Woodside Methodist Episcopal Church | Woodside | `51a16e24-81a1-4375-8280-94f8b199e529` | held | HELD | [{'label': 'Final', 'scores': '3/3.5/3/3.5/2.5 = 3.1'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.3'}] |

## Census refs without a sculpt script yet

- 01001005 Durham--Shores House — status unmatched, held: no defensible footprint: nearest candidate 262.5m score 0.0
- 01001009 White--Warren Tenant House — status unmatched, held: no defensible footprint: nearest candidate 291.5m score 0.0
- 02001491 St. Joseph's Industrial School — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100004082 Downtown Harrington Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000258 Dickinson, John, House — status unmatched, held: no candidate footprint within 300m of NRHP point
- 71000217 Octagonal Schoolhouse — status unmatched, held: no defensible footprint: nearest candidate 13.3m score 26.7
- 71000220 Allee House — status unmatched, held: no candidate footprint within 300m of NRHP point
- 72000277 Bradford-Loockerman House — status unmatched, held: no defensible footprint: nearest candidate 9.5m score 30.5
- 72000278 Delaware State Museum Buildings — status unmatched, held: no defensible footprint: nearest candidate 25.5m score 14.5
- 72000282 Duck Creek Village — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 72001500 Christ Church — status unmatched, held: no defensible footprint: nearest candidate 8.6m score 31.4
- 73000485 Camden Friends Meetinghouse — status unmatched, held: no defensible footprint: nearest candidate 6.9m score 33.1
- 73000486 Jones, Enoch, House — status unmatched, held: no defensible footprint: nearest candidate 30.0m score 26.1
- 73000488 Greenwold — status unmatched, held: no defensible footprint: nearest candidate 12.8m score 27.2
- 73000489 Great Geneva — status unmatched, held: no defensible footprint: nearest candidate 16.0m score 24.0
- 73000492 Barratt Hall — status unmatched, held: no defensible footprint: nearest candidate 6.1m score 33.9
- 73000493 Bonwell House — status unmatched, held: no defensible footprint: nearest candidate 21.0m score 19.0
- 73000497 Snowland — status unmatched, held: no candidate footprint within 300m of NRHP point
- 73000500 Reed, Jehu, House — status unmatched, held: no defensible footprint: nearest candidate 33.3m score 6.7
- 73000503 Bannister Hall and Baynard House — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 73002231 Lindale,John B.,House — status unmatched, held: no defensible footprint: nearest candidate 295.1m score 0.0
- 74000595 Camden Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74000597 Macomb Farm — status unmatched, held: no defensible footprint: nearest candidate 16.5m score 23.5
- 74000598 Cheyney Clow's Rebellion, Scene of — status unmatched, held: site: tier S, never forced into a building footprint
- 74000599 Somerville — status unmatched, held: no defensible footprint: nearest candidate 156.0m score 30.0
- 75000542 Bullen, John, House — status unmatched, held: no defensible footprint: nearest candidate 7.0m score 33.0
- 75002101 Delaware Boundary Markers — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 76000570 Vogl House — status unmatched, held: no defensible footprint: nearest candidate 245.5m score 0.0
- 76000571 Cow Marsh Old School Baptist Church — status unmatched, held: no defensible footprint: nearest candidate 27.0m score 13.0
- 77000383 Dover Green Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 77000385 Frederica Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78000889 Truitt, Gov. George, House — status unmatched, held: no defensible footprint: nearest candidate 6.7m score 33.3
- 78000891 Golden Mine — status unmatched, held: no defensible footprint: nearest candidate 16.6m score 23.4
- 78000892 Wilkerson, J. H., & Son Brickworks — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79000622 Victorian Dover Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79000624 Port Mahon Lighthouse — status unmatched, held: site: tier S, never forced into a building footprint
- 79003231 Logan School House K-834 — status unmatched, held: no defensible footprint: nearest candidate 6.7m score 33.3
- 80000930 Smyrna Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82001025 Walnut Farm — status unmatched, held: no defensible footprint: nearest candidate 82.8m score 25.0
- 82001026 Raymond Neck Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82001863 Woodlawn — status unmatched, held: no defensible footprint: nearest candidate 9.9m score 30.1
- 82002313 Coombe Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82002314 Fennimore Store — status unmatched, held: no defensible footprint: nearest candidate 25.2m score 39.8
- 83001357 North Milford Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83001360 Arnold, George, House — status unmatched, held: no candidate footprint within 300m of NRHP point
- 83001361 Attix, Thomas, House — status unmatched, held: no defensible footprint: nearest candidate 123.9m score 46.7
- 83001365 Clark-Pratt House — status unmatched, held: no candidate footprint within 300m of NRHP point
- 83001367 Denny, T. H., House — status unmatched, held: no defensible footprint: nearest candidate 15.8m score 24.2
- 83001369 Green Mansion House — status unmatched, held: no candidate footprint within 300m of NRHP point
- 83001370 Griffith's Chapel — status unmatched, held: no defensible footprint: nearest candidate 7.2m score 32.8
- 83001371 Hill, Robert, House — status unmatched, held: no candidate footprint within 300m of NRHP point
- 83001372 Hoffecker-Lockwood House — status unmatched, held: no defensible footprint: nearest candidate 375.4m score 30.0
- 83001374 Lamb, Thomas, Farm — status unmatched, held: no defensible footprint: nearest candidate 22.0m score 18.0
- 83001375 KATHERINE M. LEE (Schooner) — status unmatched, held: structure: tier S, never forced into a building footprint
- 83001378 MAGGIE S. MYERS (schooner) — status unmatched, held: structure: tier S, never forced into a building footprint
- 83001379 McDaniel, Delaplane, House — status unmatched, held: no defensible footprint: nearest candidate 375.4m score 30.0
- 83001385 Lamb, Thomas, House — status unmatched, held: no-model: only candidate is Thomas Lamb House barn, house footprint absent in Overture 2026-12-16.0; rematch future release
- 83001396 Kenton Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83001406 Stevens, William, House — status unmatched, held: no candidate footprint within 300m of NRHP point
- 83003504 Cummins, David J., House — status unmatched, held: no defensible footprint: nearest candidate 286.6m score 2.5
- 84000286 Little Creek Hundred Rural Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86001506 Lewis Family Tenant Agricultural Complex — status unmatched, held: no defensible footprint: nearest candidate 108.5m score 30.0
- 86003037 Wyoming Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87002433 Felton Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 89000286 Fourteen Foot Bank Light — status unmatched, held: structure: tier S, never forced into a building footprint
- 93001516 Thomas' Methodist Episcopal Chapel — status unmatched, held: no defensible footprint: nearest candidate 13.2m score 26.8
- 94001389 Star Hill AME Church — status unmatched, held: no defensible footprint: nearest candidate 23.0m score 17.0
- 98001093 Bethel Methodist Protestant Church — status unmatched, held: no defensible footprint: nearest candidate 220.1m score 13.8
- 98001094 Todd's Chapel — status unmatched, held: no defensible footprint: nearest candidate 212.0m score 0.0
