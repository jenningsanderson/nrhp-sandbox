# Maricopa County, Arizona — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `arizona-maricopa-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 446 · sculpt scripts: 276 · census refs without sculpt: 170
- Index counts: `{"entries": 446, "finished": 66, "held": 210, "queued": 0, "unmatched": 170, "publishableRefs": 66}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000145](00000145/README.md) | Ross, John M., House | Phoenix | `5e35322b-7419-4f16-9204-d0f381b78a6e` | held | HELD | 3.4 |
| [00000461](00000461/README.md) | Tempe Woman's Club | Tempe | `d84d53c1-9791-4eb6-9d91-5be52ed2bb05` | held | PASS | 3.5 |
| [00001126](00001126/README.md) | Cave Creek Service Station | Cave Creek | `c4be6229-509b-4a36-8ab8-b923be410d42` | finished | PASS | 4.0 |
| [00001266](00001266/README.md) | Angulo--Hostetter House | Mesa | `fcf606a5-91f6-45de-a81a-3d8334fce15e` | held | HELD | 3.2 |
| [00001323](00001323/README.md) | Irving School | Mesa | `c419b167-8d8b-4575-9af5-3e3c2849cff6` | finished | PASS | 3.8 |
| [01000479](01000479/README.md) | Smurthwaite House | Phoenix | `82209238-95c6-45ce-83e9-f4fdf3cc370d` | held | HELD | 3.2 |
| [01000906](01000906/README.md) | Lehi School | Mesa | `213c0b12-1151-48ce-9921-8f69b2b61f36` | held | HELD | 3.4 |
| [01001172](01001172/README.md) | Tubercular Cabin | Cave Creek | `e0958177-5b76-4b82-84dd-090b318042b5` | held | HELD | 3.0 |
| [02000420](02000420/README.md) | Palmer, E. Payne, House | Phoenix | `d2977a9b-1cb9-4b45-95fb-373eb596b860` | held | HELD | 3.1 |
| [02000800](02000800/README.md) | 915 E. Pierce Street/Grand Pyramid House | Phoenix | `45e94f17-0138-4967-9ef2-92896e71f15c` | held | HELD | 3.1 |
| [02001723](02001723/README.md) | Hunt Bass Hatchery Caretaker's House | Phoenix | `1c28b236-7671-4ddd-ae79-d22ea27592fa` | held | HELD | 3.2 |
| [03000901](03000901/README.md) | Rancho Arroyo | Phoenix | `4c187c83-6793-4517-ad98-50bf556c8fd3` | held | HELD | 3.1 |
| [05000421](05000421/README.md) | Buckhorn Baths Motel | Mesa | `059ecd0c-4c79-45fa-ae73-a8b316c1c7bc` | held | HELD | 3.3 |
| [05001197](05001197/README.md) | Selleh House | Tempe | `4c34f475-5ec1-4fca-9f26-f534ba6a5728` | held | PASS | 3.6 |
| [05001198](05001198/README.md) | Alma Ward Meeting House | Mesa | `a13cd078-1d50-4c55-8f75-c4d226e6c419` | held | HELD | 3.1 |
| [05001502](05001502/README.md) | First Methodist Episcopal Church of Glendale Sanctuary | Glendale | `0a3c2ead-b006-4a71-8f62-050d1a4ec1f0` | held | PASS | 3.6 |
| [05001503](05001503/README.md) | Glendale Grammar School One-room Class Building | Glendale | `cf36977f-9b90-4dbf-8b91-db87bb7be5a9` | finished | PASS | 3.5 |
| [05001504](05001504/README.md) | Tinker, C.H., House | Glendale | `b6fcc321-b581-40db-b77a-ca7c458605f6` | held | PASS | 3.5 |
| [06000326](06000326/README.md) | Glendale High School Auditorium | Glendale | `e58823d5-dadc-4a3c-9e48-62caf4d5a007` | finished | PASS | 3.7 |
| [06000768](06000768/README.md) | McNair, Jonas, House | Glendale | `56000ef2-d26e-4cb7-967b-f1d5b9be1319` | held | PASS | 3.5 |
| [06000912](06000912/README.md) | Wickenburg--Boetto House | Wichenburg | `28a2af5f-6713-4faf-b5e8-72b412846c21` | finished | PASS | 3.5 |
| [07000836](07000836/README.md) | Chandler High School | Chandler | `228e67e1-6ab1-449e-90b4-d06d16e3190d` | held | HELD | 3.4 |
| [07001333](07001333/README.md) | Frankenberg House | Tempe | `e49dd04f-9d60-4ec4-9118-365cc24fc0b1` | held | HELD | 3.0 |
| [07001334](07001334/README.md) | Phoenix Towers | Phoenix | `380f5975-1445-4a62-8de4-3d41aec49320` | finished | PASS | 3.6 |
| [08000123](08000123/README.md) | Bunch, E.C., House | GLendale | `4b5cad48-399b-429f-90c9-7b27f568e82c` | held | HELD | 3.4 |
| [08001313](08001313/README.md) | Bragg's Pies Building | Phoenix | `f68edab1-74aa-4816-b0ac-a6374486ac4e` | held | HELD | 3.2 |
| [08001405](08001405/README.md) | Valley Field Riding and Polo Club | Scottsdale | `f20e88fe-af49-4613-b927-3a4548526803` | finished | PASS | 3.5 |
| [09000246](09000246/README.md) | Dowdy, George O., Rental Cottage | Glendale | `a474d311-394b-47d6-ac8d-04ac0884e5eb` | held | HELD | 3.2 |
| [09000311](09000311/README.md) | McCullough-Price House | Chandler | `c8a71b7c-10bd-4320-b1ba-cbf7da6dd08b` | finished | PASS | 3.7 |
| [09000609](09000609/README.md) | Bennitt Mansion | Phoenix | `f2a54675-aa64-45c2-bf30-0aecbffe1400` | held | HELD | 3.4 |
| [09000953](09000953/README.md) | Hubbard, L. Ron, House | Phoenix | `9cbfbc37-0109-4c8e-b940-a76876fcb616` | held | HELD | 3.4 |
| [09001112](09001112/README.md) | Palm Lane Gardens | Phoenix | `a4dc64ea-14ae-442b-a4d8-ca258d5a506b` | held | HELD | 3.6 |
| [09001113](09001113/README.md) | Villa del Coronado | Phoenix | `a4c4e336-b652-40f2-929e-765f4a0d0a05` | held | HELD | 3.2 |
| [09001160](09001160/README.md) | Buckeye Union High School School A-Wing | Buckeye | `a5663b84-a516-4f0b-8204-326a7249f5d2` | held | HELD | 3.4 |
| [100000455](100000455/README.md) | Executive Towers | Phoenix | `89f86b97-953d-4550-91b0-b8c12a05337c` | finished | PASS | 3.7 |
| [100000551](100000551/README.md) | Peoria High School Old Main | Peoria | `d54b1a64-d08e-4418-bf5f-620485a3f6c5` | finished | PASS | 3.8 |
| [10000108](10000108/README.md) | Arizona Army National Guard Arsenal | Phoenix | `b97013c1-f236-42ae-9096-43479b23b396` | held | PASS | 3.7 |
| [100001229](100001229/README.md) | Hilgeman, Franklin, House | Phoenix | `6314e650-27c2-4e21-86e7-d0fc24627c94` | finished | PASS | 3.7 |
| [10000153](10000153/README.md) | Converse, Ralph, House | Phoenix | `41e5722b-8262-47d8-9877-64eb5681cde7` | held | HELD | 3.0 |
| [10000154](10000154/README.md) | Asbury, Cline R. / Riney B. Salmon House | Phoenix | `0711a002-ca30-44df-8834-c46ea23a13d9` | held | HELD | 3.2 |
| [10000155](10000155/README.md) | Olney, George A/Everett E. Ellinwood House | Phoenix | `7dcdf904-e29c-4b42-90a6-797887e53f64` | held | HELD | 2.8 |
| [100001557](100001557/README.md) | Pemberton, Sarah H., House | Phoenix | `f86c0349-c2d2-47e6-9b95-898023fbe343` | held | HELD | 3.4 |
| [10000156](10000156/README.md) | Vradenburg, George H., House | Phoenix | `31d348ac-3fb4-4782-9d09-265f58ad15eb` | held | HELD | 2.8 |
| [10000173](10000173/README.md) | Kerr, Louise Lincoln, House and Studio | Scottsdale | `4c5be453-8db8-4f97-bc80-6d9ce78cb0e2` | held | HELD | 2.8 |
| [100001786](100001786/README.md) | Beadle House No. 11 | Phoenix | `273be971-b747-4930-ab16-0dccb5b76ecf` | held | HELD | 3.2 |
| [100002146](100002146/README.md) | Ponderosa II | Mesa | `ee0add91-5d66-400f-ab9c-050955e09a6a` | held | HELD | 3.2 |
| [100002209](100002209/README.md) | Borah House | Phoenix | `c73b7797-b52a-4c8a-b2cc-ad3fe89a16de` | held | HELD | 3.0 |
| [100002979](100002979/README.md) | Our Lady of Perpetual Help Mission Church | Scottsdale | `f58a7d56-7490-4601-bdfc-40bc330699e4` | finished | PASS | 3.6 |
| [100002980](100002980/README.md) | Stout's Hotel | Gila Bend | `d5b5b7c9-8977-4408-9486-124b90a4b8a5` | held | HELD | 3.2 |
| [100003064](100003064/README.md) | Phoenix Motor Company | Phoenix | `021f7bc3-2b6c-41ca-b002-988ed36a7c10` | held | HELD | 3.2 |
| [100003124](100003124/README.md) | Roman Roads | Phoenix | `851a4432-ea91-4bef-8808-c9ba8dfe907d` | held | HELD | 3.2 |
| [100003323](100003323/README.md) | Celebrity Theatre | Phoenix | `0049132e-f67f-48a6-8384-f0365e866f11` | finished | PASS | 3.8 |
| [100004185](100004185/README.md) | O'Connor, Sandra Day, House | Tempe | `68f506f3-dc73-470e-8a57-8b24531ebe59` | held | HELD | 3.0 |
| [100004509](100004509/README.md) | Jefferson Hotel | Phoenix | `1cc9c3fe-c137-4e7f-bc9c-c21241cf330b` | finished | PASS | 3.6 |
| [100004993](100004993/README.md) | Peoria Jail House | Peoria | `46bcf61f-039a-48ad-a42c-dbe475b96a81` | held | HELD | 2.8 |
| [100005074](100005074/README.md) | McCornack, Colonel Willard H., House | Phoenix | `2ba02cc3-b72a-49b8-979f-ce9bf9bf8775` | held | HELD | 2.8 |
| [100005297](100005297/README.md) | Avery, Frank and Emma, House | Phoenix | `c605c53b-63d6-48b8-9e74-ed45a69c1c87` | held | HELD | 2.8 |
| [100006317](100006317/README.md) | U.S. Courthouse and Federal Office Building | Phoenix | `7393b670-2a52-47ed-9fa8-afb0b4860678` | held | HELD | 2.6 |
| [100006596](100006596/README.md) | Buckeye Woman’s Club | Buckeye | `b08686ae-3326-417c-a477-03e286aeb8e3` | held | HELD | 3.1 |
| [100006706](100006706/README.md) | Glaus House | Paradise Valley | `0225dcc9-2d64-4b85-8903-0a8227320a70` | held | HELD | 2.5 |
| [100007156](100007156/README.md) | Wright, David and Gladys, House | Phoenix | `b297e959-9a15-4a6b-9279-a79d780207ef` | held | HELD | 3.4 |
| [100007157](100007157/README.md) | Valley National Bank Branch No. 10 | Phoenix | `94ebff63-ec45-4abe-b8a1-1cd6df1fbbda` | held | HELD | 3.2 |
| [100007876](100007876/README.md) | Kiva Craft Center | Scottsdale | `071454a6-b31e-45d1-8f61-84f7fe24d07b` | held | HELD | 3.1 |
| [100008046](100008046/README.md) | Wranglers Roost | Phoenix | `1dbed13f-e753-4917-a5b7-8a37939c9cb7` | held | HELD | 2.8 |
| [100008580](100008580/README.md) | Knorpp, Walter Wesley, House | Phoenix | `db5ec8f4-6173-4c52-9ff6-23f4596e9456` | held | HELD | 2.9 |
| [100008581](100008581/README.md) | Scottsdale North | Scottsdale | `5a0637ff-4e30-4951-8bb2-0c188e486589` | held | HELD | 2.9 |
| [100008909](100008909/README.md) | Ainsworth, Eliza and Charles, House | Phoenix | `5f4749fd-ecfd-4841-8dc8-77c74b4600ff` | held | HELD | 2.9 |
| [100010454](100010454/README.md) | Snyder, Dr. Bertram L., House | Phoenix | `ecb1f27a-605e-4aee-8597-775f7c3db56b` | finished | PASS | 3.5 |
| [10001161](10001161/README.md) | Halm, George M. and Howard, Mary Alverda, House | Phoenix | `731d09be-50bf-4ef6-8998-8298fb69c206` | held | HELD | 3.4 |
| [10001162](10001162/README.md) | England, Abner Elliot--Lawrence, Guy Hidden, House | Phoenix | `bf7cafe8-22c8-4dee-aaa6-41380570ceef` | finished | PASS | 3.5 |
| [10001163](10001163/README.md) | Diller, Adam, House | Phoenix | `883d3adb-6449-4859-b94a-425bb8206452` | held | HELD | 3.3 |
| [10001164](10001164/README.md) | Conway, Colonel Edward Power, House | Phoenix | `969ed7dd-5ef8-4914-bb73-dae22e317727` | finished | PASS | 3.5 |
| [10001165](10001165/README.md) | Bohn, Louis J. and Lee, Gertrude, House | Phoenix | `7550c2b3-54da-4bf1-89b8-d1e2f3ddd496` | finished | PASS | 3.6 |
| [10001167](10001167/README.md) | Smith, Walter Lee, House | Phoenix | `51c1136b-c90d-496b-95a3-ece3b6cc51d9` | held | HELD | 3.1 |
| [10001168](10001168/README.md) | Morgan, David--Bronson, Earl A., House | Phoenix | `e6e8cfc0-4234-4149-8dd5-5627b2945cc2` | held | HELD | 3.0 |
| [10001169](10001169/README.md) | Jacobs, Judge Fred C., House | Phoenix | `64c00745-225d-4451-ac32-9642f74d04b1` | held | HELD | 3.3 |
| [11000043](11000043/README.md) | Temple Beth Israel | Phoenix | `25bb116a-b92f-4cea-8dc3-486cd8e53e64` | held | HELD | 3.3 |
| [11000206](11000206/README.md) | Eisendrath, Rose, House | Tempe | `bc7e8437-fa4c-4d92-84d4-8925c2f5f0d2` | held | HELD | 3.3 |
| [11000463](11000463/README.md) | Koontz, Kinter K. | Phoenix | `e541c3dc-0faf-4a6e-9d8f-14ddb168d099` | finished | PASS | 3.5 |
| [12000240](12000240/README.md) | Alston, Dr. Lucius Charles, House | Mesa | `3764c431-eae7-40d7-bb88-082aaa1fef53` | held | HELD | 3.3 |
| [12000295](12000295/README.md) | Moeur, Gov. Benjamin B., House | Tempe | `98c5d030-d9e8-4043-bfa5-d88dfc4d95ed` | finished | PASS | 3.6 |
| [12000493](12000493/README.md) | First Presbyterian Church of Peoria | Peoria | `2c6512a3-e1ab-4c8f-bcea-f33d9a9cbfaa` | held | PASS | 3.6 |
| [15000022](15000022/README.md) | Sun City DEVCO Model No.1 | Sun City | `4c36ae71-b50d-4b4c-9a68-f351dc5b7053` | finished | PASS | 3.7 |
| [16000071](16000071/README.md) | Boomer, Jorgine, House | Phoenix | `1e5c41e9-060e-4883-8044-2214b45fa530` | held | HELD | 3.3 |
| [16000266](16000266/README.md) | Falcon Field World War II Aviation Hangers | Mesa | `dc3c5f0e-1775-4ca0-a359-3e32c11ac9db` | held | HELD | 3.3 |
| [16000490](16000490/README.md) | Welnick Arcade Market and Liefgreen Seed Company Building | Phoenix | `7ac75e7a-7bfd-41ce-b395-430a0715f101` | held | HELD | 3.3 |
| [16000630](16000630/README.md) | Regency House | Phoenix | `602b0eed-0604-4ab1-bad2-045ed5523681` | finished | PASS | 3.9 |
| [16000681](16000681/README.md) | General Sales Company Warehouse | Phoenix | `28513459-dcd0-42a6-86bc-b027e960a8ec` | held | HELD | 3.2 |
| [16000700](16000700/README.md) | Hilvert, Fred G., House | Phoenix | `0be989b4-09bb-4e47-859a-86d26e371c3c` | finished | PASS | 3.7 |
| [16000782](16000782/README.md) | Cook, Neil and Louise, House | Phoenix | `2394b27e-b0df-49ff-9b72-0e533fc3f027` | finished | PASS | 3.5 |
| [71000112](71000112/README.md) | Rosson, Dr. Roland Lee, House | Phoenix | `cb02d3ce-02ad-4a58-9b2a-a18b9ec53018` | held | PASS | 3.7 |
| [72000197](72000197/README.md) | Farmer-Goodwin House | Tempe | `68917eef-defa-4328-aa08-e03156eb2c70` | held | HELD | 3.4 |
| [74000455](74000455/README.md) | Arizona State Capitol Building | Phoenix | `d586ff6c-157d-4b14-af1f-7c55452390b5` | finished | PASS | 3.5 |
| [74000456](74000456/README.md) | Phoenix Carnegie Library And Library Park | Phoenix | `d283e824-da33-461e-bf91-da2e0aafa351` | finished | PASS | 3.7 |
| [74000458](74000458/README.md) | Hackett, Roy, House | Tempe | `ed9602ea-6159-4e66-b754-14ade15963db` | held | HELD | 3.3 |
| [76000375](76000375/README.md) | Evans House | Phoenix | `60278f6b-2c26-4a84-93f6-f2959a275d3d` | finished | PASS | 3.5 |
| [77000237](77000237/README.md) | Monroe School | Phoenix | `227a4f5c-7781-4122-9afd-fc220f78f914` | finished | PASS | 3.5 |
| [78000548](78000548/README.md) | Beet Sugar Factory | Glendale | `0408b708-51fd-4f94-b10f-7ad289a4e536` | held | HELD | 3.4 |
| [78000551](78000551/README.md) | St. Mary's Church | Phoenix | `1628b5be-834e-4c64-b5de-3031556e1042` | finished | PASS | 3.8 |
| [78000552](78000552/README.md) | St. Mary's Church--Our Lady of Mount Carmel Catholic Church | Tempe | `94bdd091-230d-48e9-ace3-8e7cb034037c` | finished | PASS | 3.7 |
| [78000553](78000553/README.md) | Petersen, Niels, House | Tempe | `a5779a79-cfdf-4ab5-9998-3fd7da65e019` | held | HELD | 3.4 |
| [79000418](79000418/README.md) | Adams School | Phoenix | `d0e5b70a-823e-4dc9-9621-b10bac0dbba5` | held | HELD | 3.4 |
| [79000419](79000419/README.md) | Andre Building | Tempe | `e844c9d4-50af-46cd-a574-72699e7ed1d1` | held | HELD | 3.4 |
| [80000762](80000762/README.md) | Gilbert Elementary School | Gilbert | `2739186a-dde2-4568-9561-69b29c02c0e5` | held | HELD | 3.1 |
| [80000764](80000764/README.md) | Vienna Bakery | Tempe | `8a45e318-0e01-45e1-b8ce-d89b7a60f7d1` | held | HELD | 3.2 |
| [80000767](80000767/README.md) | Tempe Hardware Building | Tempe | `b5ab4646-b1e2-442c-824d-49932901e103` | held | PASS | 3.5 |
| [82002078](82002078/README.md) | San Marcos Hotel | Chandler | `c51314a3-86cb-4dd8-97a2-fc107bf80d61` | held | HELD | 3.0 |
| [82002079](82002079/README.md) | Scott, Robert, House | Mesa | `eadf61a4-3014-4765-96d8-57dcaf11391f` | held | HELD | 3.3 |
| [82002080](82002080/README.md) | Central School | Peoria | `26f40a83-c955-4638-9ddf-d5669e883449` | finished | PASS | 3.5 |
| [82002081](82002081/README.md) | First Baptist Church | Phoenix | `2a2fce13-1b4e-4573-898c-fa740de9da0a` | held | HELD | 3.4 |
| [82002082](82002082/README.md) | Hotel Westward Ho | Phoenix | `5b4d9509-2957-428a-b177-b55e6d6a2acb` | held | HELD | 3.4 |
| [82002083](82002083/README.md) | Kenilworth Elementary School | Phoenix | `5ce6df9c-7245-4601-a9ca-a781660dceca` | held | HELD | 3.4 |
| [82002084](82002084/README.md) | Ong's, Jim, Market | Phoenix | `c502014a-2174-4cd7-acfb-73bffeb38e75` | held | HELD | 3.4 |
| [82002086](82002086/README.md) | Titus, Frank, House | Scottsdale | `99ea6c2b-07d4-412d-b0a6-72cc07b7f280` | finished | PASS | 3.6 |
| [82002087](82002087/README.md) | Garcia School | Wickenburg | `4dc2fbe7-6649-444f-b1bc-392806fbbe62` | held | PASS | 3.6 |
| [83002991](83002991/README.md) | First National Bank of Glendale Building | Glendale | `f1db342e-db39-4643-9628-dcd91a3f1606` | held | HELD | 3.4 |
| [83002992](83002992/README.md) | Gibbes, Carter W., House | Phoenix | `2f38eb48-fad0-4b8d-ba35-4ba3646ebf40` | held | HELD | 3.3 |
| [83002993](83002993/README.md) | U.S. Post Office | Phoenix | `353e204f-5cc3-43ee-a6db-3c3642401c38` | finished | PASS | 3.9 |
| [83003449](83003449/README.md) | Anderson, Helen, House | Phoenix | `01c1d4a1-6d33-46dd-be93-4e411c134b28` | held | HELD | 3.3 |
| [83003451](83003451/README.md) | Celora Stoddard/Lon Harmon House | Phoenix | `558b2928-876f-43ff-83eb-5685c7c4f096` | held | HELD | 3.4 |
| [83003455](83003455/README.md) | Concrete Block House | Phoenix | `115eb1ea-c798-495e-9b1d-0ebf440c1f42` | held | HELD | 3.2 |
| [83003456](83003456/README.md) | Concrete Block House | Phoenix | `4d5920cd-cec3-4e25-9c8d-704744b637b3` | held | HELD | 3.2 |
| [83003466](83003466/README.md) | Dunlap, Charles H., House | Phoenix | `1eec30f1-d3a5-4da1-b3a8-5c5b3b69091a` | finished | PASS | 3.7 |
| [83003472](83003472/README.md) | Elizabeth Seargeant-Emery Oldaker House | Phoenix | `4b749eec-ebe1-4746-92b1-f1ab61bca306` | held | HELD | 3.4 |
| [83003476](83003476/README.md) | Humbert, William K., House | Phoenix | `c1796410-3715-4e13-b439-415f81bc96d0` | held | HELD | 3.5 |
| [83003493](83003493/README.md) | Pierce, Harry E., House | Phoenix | `41c6a580-bc2c-4708-9bf4-ffbd4f1593bd` | held | HELD | 3.4 |
| [83003498](83003498/README.md) | San Carlos Hotel | Phoenix | `92aa73b6-0d1d-49bf-872e-9d9670c7b1de` | held | HELD | 3.3 |
| [83003500](83003500/README.md) | Pieri-Elliot House | Phoenix | `16d4594f-255b-45b3-93ab-83ed2b40d752` | held | HELD | 3.3 |
| [84000171](84000171/README.md) | Borden Milk Co. Creamery and Ice Factory | Tempe | `0fc5dd2d-dfa2-4e41-bbd5-64e554e48c0c` | held | HELD | 2.8 |
| [84000173](84000173/README.md) | Hayden, C. T., House | Tempe | `4949b2f9-d281-4fc8-9054-f69d32fd240c` | held | HELD | 3.2 |
| [84000176](84000176/README.md) | White, E. M., Dairy Barn | Tempe | `a856219a-912f-48a7-8d0d-62e156012894` | finished | PASS | 3.8 |
| [84000693](84000693/README.md) | Elliott House | Tempe | `984a6c95-3082-49cd-a159-b79ede7d5edc` | held | HELD | 3.2 |
| [84000708](84000708/README.md) | Gonzales-Martinez House | Tempe | `d82c70fb-742b-44a4-aaaf-6c392f88ef53` | held | HELD | 3.1 |
| [84000710](84000710/README.md) | Goodwin Building | Tempe | `1aa98bd5-2085-4cd5-ae75-1c353a64e619` | held | HELD | 3.3 |
| [84000716](84000716/README.md) | Harrington-Birchett House | Tempe | `02f41557-0c26-46c7-85ce-59053692a5c2` | held | HELD | 3.4 |
| [84000720](84000720/README.md) | Hiatt House | Tempe | `ebaff510-dda8-444d-911b-3ef841203993` | held | HELD | 3.3 |
| [84000726](84000726/README.md) | Laird, Hugh, House | Tempe | `f340572f-1347-477c-b229-8567020744e6` | held | HELD | 3.2 |
| [84000730](84000730/README.md) | Moeur, W. A., House | Tempe | `3b1b83a6-0e4b-4650-a980-301788f03388` | held | HELD | 3.4 |
| [84000733](84000733/README.md) | Morrow-Hudson House | Tempe | `5b6db1df-806a-4cde-8f77-2066ef8c0288` | held | HELD | 3.2 |
| [84000734](84000734/README.md) | Mullen, C. P., House | Tempe | `aabdbdee-ce20-46d6-8a2e-79b4071b65e6` | held | HELD | 3.5 |
| [84000738](84000738/README.md) | Redden, Byron, House | Tempe | `d1c75789-1da7-4c1d-9633-e844e9f1dabb` | held | HELD | 3.3 |
| [84000740](84000740/README.md) | Scudder, B. H., Rental House | Tempe | `b50345db-0329-4441-9961-a412c639f043` | held | HELD | 3.3 |
| [84000745](84000745/README.md) | Walker, Harry, House | Tempe | `0686e525-0504-43b0-9e03-6aaa7b1236bb` | held | HELD | 3.3 |
| [84000786](84000786/README.md) | Rancho Joaquina House | Phoenix | `1a5b7bbd-dca8-4b83-aa32-865b5f2b090e` | held | HELD | 3.4 |
| [85000052](85000052/README.md) | Main Building, Tempe Normal School | Tempe | `5066b6de-e56e-4fb5-be4c-ba9bf999935d` | finished | PASS | 3.5 |
| [85000053](85000053/README.md) | Matthews Hall | Tempe | `f0d354c9-e69a-4a72-a91b-1054d8b26292` | finished | PASS | 3.5 |
| [85000054](85000054/README.md) | President's House | Tempe | `d48e2afa-9b57-4335-82be-19d42d49bea4` | held | HELD | 3.3 |
| [85000188](85000188/README.md) | Douglas, Lewis, House | Phoenix | `faf8d355-7075-4249-a261-d82e070a1a5f` | finished | PASS | 3.8 |
| [85001475](85001475/README.md) | Stoughton, Ralph H., Estate | Phoenix | `abb86c04-09ff-49fd-9043-6a93142ef8b4` | finished | PASS | 3.6 |
| [85002041](85002041/README.md) | 6th Avenue Hotel-Windsor Hotel | Phoenix | `0c89139c-ac32-474e-8322-f505a47435f3` | held | HELD | 3.3 |
| [85002042](85002042/README.md) | Anchor Manufacturing Co. | Phoenix | `8309e48e-3fb0-49cb-8921-584950315ab4` | finished | PASS | 3.6 |
| [85002044](85002044/README.md) | Arizona Compress & Warehouse Co. Warehouse | Phoenix | `09313dfb-cc6e-47ea-b32a-3b4420ed676e` | held | HELD | 3.2 |
| [85002046](85002046/README.md) | Arvizu's El Fresnal Grocery Store | Phoenix | `b492aaab-c358-4c1b-94b1-0afe90d7d665` | held | HELD | 3.1 |
| [85002047](85002047/README.md) | Baird, F. S., Machine Shop | Phoenix | `3bc664a4-7aff-4e50-83c9-d8b12bbd5b26` | finished | PASS | 3.7 |
| [85002048](85002048/README.md) | Bayless, J. B., Store No. 7 | Phoenix | `54e68324-00c9-4906-b1fe-f95b63c99b28` | finished | PASS | 3.6 |
| [85002049](85002049/README.md) | Brown's Pharmacy | Phoenix | `6edd2e0c-fc01-487a-95f1-b05eaaf0a828` | held | HELD | 3.0 |
| [85002051](85002051/README.md) | Chambers Transfer & Storage Co.-Central Warehouse | Phoenix | `c18065f4-8288-4811-a050-ff2d11f7e6e6` | held | HELD | 3.1 |
| [85002052](85002052/README.md) | Chambers Transfer & Storage Co. | Phoenix | `628d055f-302c-47ed-961b-386de9db342b` | held | HELD | 3.0 |
| [85002054](85002054/README.md) | Copeland & Tracht Service Station | Phoenix | `62c22a99-bae7-4cbf-8bf3-880720d57504` | held | HELD | 3.1 |
| [85002056](85002056/README.md) | Fry Building-Baxter Block | Phoenix | `ca81dc88-fb78-477b-8da2-eb63e53bc5d7` | finished | PASS | 3.5 |
| [85002057](85002057/README.md) | Gerardo's Building | Phoenix | `65ac9497-994d-4af9-932f-cdae1968148c` | held | HELD | 3.1 |
| [85002058](85002058/README.md) | Hanny's | Phoenix | `13ebadbb-a795-412e-b825-90426e48748c` | held | HELD | 3.2 |
| [85002059](85002059/README.md) | Heard Building | Phoenix | `cb368fea-ddbe-48f9-86db-7d405fddfb1c` | held | HELD | 3.3 |
| [85002062](85002062/README.md) | Hurley Building | Phoenix | `241a08bf-987e-444a-beac-35d5eb083bcd` | held | HELD | 3.2 |
| [85002063](85002063/README.md) | Knights of Pythias Building | Phoenix | `233d983e-6b43-47ec-955d-23e24cb07de0` | held | HELD | 3.0 |
| [85002065](85002065/README.md) | Grunow, Lois, Memorial Clinic | Phoenix | `9e405c60-67b2-4976-b0a4-678c450db742` | held | HELD | 3.1 |
| [85002066](85002066/README.md) | Ong Yut Geong Wholesale Market | Phoenix | `cec63240-6711-4767-b0b5-d01bffddca04` | held | HELD | 2.2 |
| [85002067](85002067/README.md) | Orpheum Theater | Phoenix | `9b1e81d2-8974-4d18-b76c-418f42d8674c` | held | HELD | 3.1 |
| [85002068](85002068/README.md) | Pay'n Takit #13 | Phoenix | `c22af8e0-97a8-401a-b189-1dedf31871a3` | held | HELD | 3.1 |
| [85002069](85002069/README.md) | Pay'n Takit #5 | Phoenix | `96d536e0-83a3-48cd-97ea-a3ce612d36cb` | held | HELD | 3.2 |
| [85002070](85002070/README.md) | Pay'n Takit #25 | Phoenix | `e9d5768b-7bf3-419b-8ca9-83b14d354eb7` | held | HELD | 3.2 |
| [85002071](85002071/README.md) | Phoenix Seed & Feed Company | Phoenix | `4d1559b6-5b58-48cc-b623-3eb352e1a70a` | held | HELD | 3.2 |
| [85002073](85002073/README.md) | Shell Oil Co. | Phoenix | `d0da396a-53bd-4b8c-b231-65c94dec1eaf` | held | HELD | 3.3 |
| [85002074](85002074/README.md) | Storage Warehouse | Phoenix | `19fcc916-7c14-44e8-8d42-7fe7c29fd28a` | held | HELD | 3.1 |
| [85002075](85002075/README.md) | Sun Mercantile Building | Phoenix | `59baa82d-2533-4af4-805b-dac9d18d8bcd` | held | HELD | 3.1 |
| [85002076](85002076/README.md) | Title and Trust Building | Phoenix | `cd7f4d09-3085-4a98-ba3c-a1a10edd3c44` | held | HELD | 3.4 |
| [85002077](85002077/README.md) | Walker, J. W., Building-Central Arizona Light & Power | Phoenix | `d2493602-1048-477d-8a65-962329ad73cb` | finished | PASS | 3.6 |
| [85002078](85002078/README.md) | Western Wholesale Drug Co. Warehouse | Phoenix | `547f4f4f-44de-4b53-a932-dc173797c6e3` | held | PASS | 3.6 |
| [85002079](85002079/README.md) | Whitney, J. T., Funeral Home | Phoenix | `8eb71ede-68eb-4ee5-b2f3-37562eb14386` | held | HELD | 3.5 |
| [85002081](85002081/README.md) | Security Building | Phoenix | `c121eb0c-4fd1-4fef-ac7b-1788a62a518a` | finished | PASS | 3.6 |
| [85002168](85002168/README.md) | Industrial Arts Building | Tempe | `2d0a2190-db95-4f1a-bc8d-9cdba15c4d17` | held | PASS | 3.6 |
| [85002169](85002169/README.md) | Administration/Science Building | Tempe | `4675d99b-c60c-49e8-8049-a20c1277bc88` | held | PASS | 3.7 |
| [85002170](85002170/README.md) | Grady Gammage Memorial Auditorium | Tempe | `e1d615f9-9bf4-4616-a7db-81e3c5abffe2` | finished | PASS | 4.0 |
| [85002171](85002171/README.md) | B. B. Moeur Activity Building | Tempe | `85e7d910-aa4f-43d2-8c65-08ea64322b71` | finished | PASS | 3.6 |
| [85002891](85002891/README.md) | Durand Grocery | Phoenix | `b9ea4b48-7411-45f1-a5c5-3b84f6ae592b` | held | HELD | 3.4 |
| [85002892](85002892/README.md) | Firestone | Phoenix | `fbc37c37-7ba0-44cf-a7dd-0e985648135c` | finished | PASS | 3.5 |
| [85002894](85002894/README.md) | Valley Plumbing & Sheet Metal | Phoenix | `5fac9d02-d79e-43e0-bf04-6b8ffce73c2e` | held | HELD | 3.4 |
| [85002895](85002895/README.md) | Rehbein Grocery | Phoenix | `d65bad11-6eb2-4877-ba24-0c0982f8cfa6` | finished | PASS | 3.6 |
| [85003056](85003056/README.md) | Union Station | Phoenix | `af9aa6de-8009-47b8-b7b8-7129d97d1c91` | held | HELD | 3.6 |
| [85003561](85003561/README.md) | Luhrs Building | Phoenix | `f3c30160-691b-47c4-b2b9-fb502ae22dd5` | held | PASS | 3.5 |
| [85003563](85003563/README.md) | Professional Building | Phoenix | `23980449-8142-474a-b724-ee93a41ea6df` | held | HELD | 3.4 |
| [86001369](86001369/README.md) | Steinegger Lodging House | Phoenix | `1507b5fa-b7d9-485b-9b76-accdd78bb995` | held | HELD | 3.4 |
| [86001553](86001553/README.md) | Yaun Ah Gim Groceries | Phoenix | `6b52af2a-8242-4fbf-815b-70b5408ed3bc` | held | HELD | 3.1 |
| [86001576](86001576/README.md) | Cactus Inn | Wickenburg | `def9ad95-de52-44fa-b845-0894f42bac0d` | held | HELD | 3.2 |
| [86001577](86001577/README.md) | City Hall and Jail | Wickenburg | `ddab7ac7-7a9f-442b-bccc-f6b6096a9062` | held | HELD | 3.0 |
| [86001578](86001578/README.md) | House at 160 Apache | Wickenburg | `eccacc9a-1e08-431a-8d14-05fce4d2d24f` | held | HELD | 3.2 |
| [86001579](86001579/README.md) | House at 170 Center | Wickenburg | `994eab75-1f86-493e-a9ba-b665895d1de5` | held | HELD | 2.9 |
| [86001580](86001580/README.md) | House at 185 Washington | Wickenburg | `28a2af5f-6713-4faf-b5e8-72b412846c21` | held | HELD | 3.0 |
| [86001581](86001581/README.md) | Jacobs House | Wickenburg | `7d73f969-5c27-4505-a3ae-a2318317b01e` | held | HELD | 3.1 |
| [86001583](86001583/README.md) | Masonic Hall | Wickenburg | `40904188-368b-4feb-97d7-8ddca6d650b2` | held | HELD | 3.2 |
| [86001584](86001584/README.md) | Municipal Light Plant | Wickenburg | `8e8ab902-abfd-4afd-9b94-cea926fecf07` | held | HELD | 2.9 |
| [86001585](86001585/README.md) | Old Barber Shop | Wickenburg | `85382f3e-a960-4509-8143-421c1b2b1807` | held | HELD | 2.8 |
| [86001586](86001586/README.md) | Old Brick Post Office | Wickenburg | `70aafbe1-811a-4db2-906d-e3c0782865c3` | held | HELD | 3.1 |
| [86001587](86001587/README.md) | Safeway Pay 'n Takit | Wickenburg | `406e2253-3410-4501-91d2-6f137ddfab1f` | held | HELD | 3.1 |
| [86001588](86001588/README.md) | Santa Fe Railroad Depot | Wickenburg | `a2e551db-84fd-4b8c-8138-e9691e893378` | finished | PASS | 3.5 |
| [86001589](86001589/README.md) | Shride House | Wickenburg | `c4f63650-1b81-4e2b-aaa3-caa41a27b190` | held | HELD | 2.9 |
| [86001590](86001590/README.md) | Storms House | Wickenburg | `4eddbaa0-3e8b-4b43-93ad-ec79d7c5e48a` | held | HELD | 3.1 |
| [86001592](86001592/README.md) | Upton, George B., House | Wickenburg | `3d88d027-dc67-4cd6-9c48-54e82659db36` | held | HELD | 3.2 |
| [86001593](86001593/README.md) | Vernetta Hotel | Wickenburg | `f5ed1ac6-c550-42ae-8829-d51c4b16f39f` | held | HELD | 3.2 |
| [86001594](86001594/README.md) | Wickenburg High School Gymnasium | Wickenburg | `3a7e954c-ba5c-4107-aaf6-bf016adae967` | held | HELD | 3.2 |
| [86001595](86001595/README.md) | Wickenburg High School and Annex | Wickenburg | `09179b15-cfed-4e28-bb86-96ef90d432b8` | held | HELD | 3.1 |
| [86002646](86002646/README.md) | Gates, Neil H., House | Phoenix | `15e1dd67-ef23-460c-b5ab-a8c9dc310cba` | held | HELD | 3.1 |
| [87000775](87000775/README.md) | Tweed, Judge Charles Austin, House | Phoenix | `5300fd2b-8a68-4af7-9d35-820b23dabf90` | held | HELD | 3.3 |
| [87001590](87001590/README.md) | Wisdom House | Wickenburg | `359228fb-575f-4491-9518-132227a2ba69` | held | HELD | 2.9 |
| [87001882](87001882/README.md) | King's Rest Hotel Motor Court | Phoenix | `74df652d-9c26-431d-a9f5-98bc59c6e3de` | held | HELD | 3.1 |
| [88003056](88003056/README.md) | Mesa Journal--Tribune FHA Demonstration Home | Mesa | `85aea7cd-6d0a-4a15-8965-81d8a6ea6404` | held | HELD | 3.2 |
| [88003237](88003237/README.md) | Maricopa County Courthouse | Phoenix | `18cde516-fb9a-4802-9bff-e4d2f22085c7` | held | PASS | 3.6 |
| [89000168](89000168/README.md) | El Zaribah Shrine Auditorium | Phoenix | `acfec9a8-612c-4f8b-a47c-2aa87bf5ebd7` | finished | PASS | 3.5 |
| [89001003](89001003/README.md) | Glendale Woman's Club Clubhouse | Glendale | `1c51e2f1-4bf9-40ad-879f-1424b19480f2` | held | HELD | 3.4 |
| [89001045](89001045/README.md) | Wrigley, William, Jr., Winter Cottage | Phoenix | `84db7505-74e5-4f41-93c9-ea5b235d4576` | held | HELD | 3.3 |
| [90000823](90000823/README.md) | Webster Auditorium | Phoenix | `fe5b81c5-89e2-4e41-b422-0588f6358fe3` | held | HELD | 3.2 |
| [90001525](90001525/README.md) | McClintock, James H., House | Phoenix | `01bfbc44-2d69-4a02-9889-1f1da2d4fb36` | finished | PASS | 3.5 |
| [91000543](91000543/README.md) | Phoenix Union Colored High School | Phoenix | `c10834a4-93de-4990-9180-c48ffa67eba2` | held | HELD | 3.4 |
| [91000544](91000544/README.md) | Osborn, William Lewis, House | Phoenix | `0fb88e12-f60f-45b9-8636-c24ce1e9747b` | held | HELD | 3.5 |
| [91000983](91000983/README.md) | Strauch House | Mesa | `395a7b77-319e-4926-811b-f17acad8491a` | held | HELD | 3.1 |
| [91000995](91000995/README.md) | Mesa Woman's Club | Mesa | `33c8ab54-742c-45d4-9dd3-150336c63912` | finished | PASS | 3.7 |
| [91001003](91001003/README.md) | Morristown Store | Morristown | `db67f930-a366-4acd-8571-82e76d743e07` | held | HELD | 3.4 |
| [93000344](93000344/README.md) | Curtis Cottage | Prescott | `95b2d604-147d-4ed9-b8df-93c72a24b2ce` | held | HELD | 3.4 |
| [93000528](93000528/README.md) | Sunflower Ranger Staiton | Punkin Center | `0d8c14b1-6391-45d8-997e-14ab7d302c69` | finished | PASS | 3.6 |
| [93000739](93000739/README.md) | Cartwright School | Phoenix | `15d7f89b-df00-4742-ab57-979f4612625a` | held | HELD | 3.4 |
| [93000740](93000740/README.md) | Dunbar School | Phoenix | `b9c2af68-1be4-4285-818f-55480f801f5b` | held | HELD | 3.4 |
| [93000741](93000741/README.md) | Whittier, John G., School | Phoenix | `acbe2289-f649-4877-9e68-531d06aef809` | held | HELD | 3.4 |
| [93000742](93000742/README.md) | Immaculate Heart of Mary | Phoenix | `6466c7fe-f4f1-4e0f-bb78-c0aa20ca39f0` | finished | PASS | 3.5 |
| [93000743](93000743/README.md) | Garfield Methodist Church | Phoenix | `b5686543-2e41-4bd2-b1ce-90080357dec0` | finished | PASS | 3.5 |
| [93000745](93000745/README.md) | First Church of Christ Scientist | Phoenix | `7944a16e-7a0c-469d-a539-3178f6e65732` | held | HELD | 3.1 |
| [93000746](93000746/README.md) | First Presbyterian Church | Phoenix | `13c361f2-63eb-45bd-aae4-c5a7f307f5d1` | held | HELD | 3.0 |
| [93000747](93000747/README.md) | Brophy College Chapel | Phoenix | `ef51cc10-728f-474d-8cf3-44f3aacbf488` | finished | PASS | 3.5 |
| [93000813](93000813/README.md) | Arizona Academy--North Hall and South Hall | Phoenix | `adac07fa-1129-49f0-8e11-4d7bbf7693da` | held | HELD | 3.1 |
| [93000814](93000814/README.md) | Franklin School | Phoenix | `c9d897e5-b26c-434b-8bc9-b9ea9d579389` | held | HELD | 3.2 |
| [93000835](93000835/README.md) | Grace Lutheran Church | Phoenix | `3151a43b-80e4-475d-b9b7-1de90a76e72b` | finished | PASS | 3.5 |
| [93001141](93001141/README.md) | Spangler--Wilbur House | Mesa | `7683f93b-5252-46a7-85d5-538ccc8bf33f` | held | HELD | 3.2 |
| [94000448](94000448/README.md) | Kitchell, Denison, House | Phoenix | `e5f03aae-9385-4c63-92ac-43ef92ddc3c1` | held | HELD | 3.3 |
| [94000571](94000571/README.md) | Scottsdale Grammar School | Scottsdale | `fcf330f0-4e7f-4984-8235-aac621c71a3b` | held | HELD | 3.3 |
| [94000574](94000574/README.md) | Ackel, Salim, House | Phoenix | `c828a4e7-a9f3-4ab7-b904-c1ae2d0684bc` | finished | PASS | 3.5 |
| [94000575](94000575/README.md) | Suhwaro Hotel | Chandler | `c01d3b93-0fc5-43b2-9dce-a888d1e5ff88` | finished | PASS | 3.6 |
| [94001520](94001520/README.md) | DeMund, Lester D., House | Phoenix | `f095ff89-7658-4db6-8082-0ae2b0866a71` | held | PASS | 3.5 |
| [94001524](94001524/README.md) | Adams, W. E., House | Phoenix | `c3c85aad-5f7e-4860-8012-d5d6e3ad4ec8` | held | PASS | 3.5 |
| [94001525](94001525/README.md) | Anderson--Johannes House | Phoenix | `38898f86-7968-4107-8fd5-08b20abcf659` | held | HELD | 3.2 |
| [94001528](94001528/README.md) | Cisney, George E., House | Phoenix | `8d4290a9-c61a-459c-95c5-7b9ff1d25bcc` | finished | PASS | 3.6 |
| [94001529](94001529/README.md) | Coe, H. M., House | Phoenix | `8eba5a19-3e5c-497f-918f-8eb4c969f9b7` | held | HELD | 3.3 |
| [94001530](94001530/README.md) | Eyrich--Kohl House | Phoenix | `5a74c2e5-7da1-461b-86e1-618e1b463f75` | held | HELD | 3.4 |
| [94001531](94001531/README.md) | Hadsell, Burgess A., House | Phoenix | `de6234d0-52b5-4686-8a47-501c77e9a2bd` | held | PASS | 3.5 |
| [94001532](94001532/README.md) | Hidden, George, House | Phoenix | `0df34923-054c-40fd-a896-b9279b61c258` | held | HELD | 3.0 |
| [94001533](94001533/README.md) | Larson, C. A., House | Phoenix | `7e5cc3cd-36da-4774-b467-483ffc0bf9ac` | held | HELD | 2.9 |
| [94001534](94001534/README.md) | Phoenix Building and Loan House | Phoenix | `db8a589e-a60d-42e7-a59b-b0d631dc6973` | held | HELD | 3.3 |
| [94001535](94001535/README.md) | Sharp, M. J., House | Phoenix | `c3c85aad-5f7e-4860-8012-d5d6e3ad4ec8` | held | HELD | 3.1 |
| [94001536](94001536/README.md) | Skinner, E. W., House | Phoenix | `1564ca4c-972f-4460-8b26-099184943a84` | held | HELD | 3.0 |
| [94001538](94001538/README.md) | House at 818 South 1st Avenue | Phoenix | `12a238fd-b9c3-42e1-8f49-8ebf6721a050` | held | HELD | 3.4 |
| [94001540](94001540/README.md) | Doughterty, J. B., and C. W. Peterson House | Phoenix | `39b489bd-84d9-4585-8847-44a83c911cad` | held | HELD | 3.0 |
| [94001605](94001605/README.md) | Elder--Moffitt House | Phoenix | `ae5e94d9-f9c1-476f-b49f-bf33f129a55b` | finished | PASS | 3.5 |
| [95000746](95000746/README.md) | Housing Storage Supply Warehouse | Mesa | `c628f7c4-b6b9-4c89-8ab9-e1ce588e50f5` | finished | PASS | 3.7 |
| [95000747](95000747/README.md) | Civil Engineering Maintenance Shop | Mesa | `41b49acd-fbba-4001-8a35-1d5da521e9d0` | held | HELD | 3.2 |
| [95001076](95001076/README.md) | Phoenix Elementary School District No. 1 Administration Building | Phoenix | `ce344164-a40d-41e8-8968-ed45a3d155a2` | held | HELD | 3.2 |
| [95001078](95001078/README.md) | Verde Park Pumphouse | Phoenix | `c9e4c8af-d707-4fba-83ee-30d1a596cacf` | held | HELD | 3.1 |
| [95001081](95001081/README.md) | Swindall Tourist Inn | Phoenix | `8102d3e6-a3ce-4c4a-9d3d-44febabb836a` | held | HELD | 3.0 |
| [95001082](95001082/README.md) | Sirrine House | Mesa | `ccb4c5c9-5108-41bd-81fb-169efede02a9` | held | HELD | 3.4 |
| [96000040](96000040/README.md) | Laveen School Auditorium | Laveen | `295039c6-d92b-4644-9090-af41c0e51fb5` | finished | PASS | 3.5 |
| [96000309](96000309/README.md) | Tovrea Castle | Phoenix | `a1c837d3-d398-4ed1-85fd-094c629de1cf` | finished | PASS | 3.9 |
| [96000529](96000529/README.md) | Nohlechek, Rhoda, House | Wenden | `ae3a7148-31ef-4cdb-8fe5-4d6150702c6f` | held | HELD | 2.9 |
| [96000760](96000760/README.md) | Squaw Peak Inn | Phoenix | `ef31a42c-f0af-4d08-bba1-9761abcbd466` | held | HELD | 3.3 |
| [96001057](96001057/README.md) | Bartlett, Samuel L., House | Phoenix | `cad28b26-d985-4c58-a9ef-a942318436a9` | finished | PASS | 3.5 |
| [96001274](96001274/README.md) | Pratt, Charles H., House | Phoenix | `7a2fc5f3-a5ef-4918-88bd-735da6c183fd` | held | HELD | 3.3 |
| [96001474](96001474/README.md) | Jones, Edward L., House | Paradise Valley | `50b70b40-8997-4af5-8d9d-cfb742b5e7f6` | held | HELD | 2.8 |
| [97001602](97001602/README.md) | Pierce, N. Clyde, House | Phoenix | `5cf4f0d0-7626-4096-857c-8eb6e758269f` | held | HELD | 3.2 |
| [98000053](98000053/README.md) | Rittenhouse Elementary School | Queen Creek | `581bffc7-ddbd-44ab-9be8-b50bf6a1aa2e` | held | HELD | 3.2 |
| [99001065](99001065/README.md) | Ellis, George, House | Scottsdale | `fd7b42b7-ed42-45b7-a1ac-ccca12a5ec8a` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 00000102 East Alvarado Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 00001127 Chandler Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 00001321 Temple Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 00001499 Windsor Square Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 01000164 Oakland Historic District (Boundary Decrease and Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 01000521 Phoenix Indian School Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 01001191 Cavness, William Edward, House — status unmatched, held: redeveloped; no defensible historic footprint
- 02001137 Initial Point of the Gila and Salt River Base Line and Meridian — status unmatched, held: site: tier S, never forced into a building footprint
- 03000530 Robson Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 03000531 West Second Street Historic District (Boundary Revision) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 05001346 North Central Avenue Streetscape Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 05001505 Floralcroft Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 05001506 Glendale Tract Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 05001548 Sacred Heart Home for the Aged — status unmatched, held: no candidate footprint within 385m of NRHP point
- 06000434 Medlock Place Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 06000468 Earll Place Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 06000767 59th Avenue Residential Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 06001262 North Encanto Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 06001317 Pioneer Military and Memorial Park — status unmatched, held: site: tier S, never forced into a building footprint
- 07000279 Margarita Place Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 07001088 Glendale Townsite--Catlin Court Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 07001174 University Park Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 07001301 Railroad Steam Wrecking Crane and Tool Car — status unmatched, held: structure: tier S, never forced into a building footprint
- 08000526 Hunt's Tomb — status unmatched, held: structure: tier S, never forced into a building footprint
- 08001307 Sun-Up Ranch (Boundary Decrease) — status unmatched, held: boundary decrease; no defensible footprint
- 08001345 Myrtle Avenue Residential Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 09000002 La Hacienda Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 09000221 Burgess Lateral Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 09000510 Arizona State Hospital Building — status unmatched, held: candidate is wrong-identity ward building; no defensible footprint
- 09000511 Southern Pacific Railroad Locomotive No. SP 2562 and Tender No. 8365 — status unmatched, held: structure: tier S, never forced into a building footprint
- 09000582 Roald Amundsen Pullman Private Railroad Car — status unmatched, held: structure: tier S, never forced into a building footprint
- 09000694 Town and Country Scottsdale Residential Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 09000959 Roosevelt Addition Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100001406 Bartlett Dam — status unmatched, held: structure: tier S, never forced into a building footprint
- 100001408 Horse Mesa Dam — status unmatched, held: structure: tier S, never forced into a building footprint
- 100001409 Horseshoe Dam — status unmatched, held: structure: tier S, never forced into a building footprint
- 100001410 Mormon Flat Dam — status unmatched, held: structure: tier S, never forced into a building footprint
- 100001411 Stewart Mountain Dam — status unmatched, held: structure: tier S, never forced into a building footprint
- 100001454 Salt River Project Diversion and Conveyance System Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 10000152 Harelson, Sarah and Jack, House — status unmatched, held: only fragments remain; no defensible footprint
- 100001660 Tucson, Cornelia and Gila Bend Railroad Caboose No. 15 — status unmatched, held: structure: tier S, never forced into a building footprint
- 100001752 Liberty Methodist Episcopal Church, South — status unmatched, held: no defensible footprint (az8-2 sculptor/judge verified)
- 100002208 Dome House — status unmatched, held: no defensible footprint (az8-2 sculptor/judge verified)
- 10000234 Northfield Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 10000235 Thunderbird Estates and The McDonald Addition Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 10000236 Village Grove 1-6 Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 10000320 Brentwood Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 10000321 Campus Vista Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 10000322 East Evergreen Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 10000323 Encanto Manor Historic District — status unmatched, held: district record; census entry only, no single building footprint forced
- 10000324 Encanto Vista Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 10000325 Garfield Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 10000326 Los Olivos Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 10000327 North Garfield Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 10000328 Villa Verde Plat A and Villa Verde Plat B Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 10000329 Woodlea Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 10000330 Yaple Park Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100004344 Pierson Place — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 10000534 West Side--Clark Addition Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 10000535 Fraser Fields Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100007166 Westwood Village and Estates Historic District (Additional Documentation) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100007472 Casa Del Northern — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100007785 Sutton Place — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100008192 Royale Gardens II — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100008193 Miracle Mile Historic District (Additional Documentation) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100008212 Sands North Townhouses Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100008342 Guadalupe Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 10000844 Phoenix Homesteads Historic District Boundary Increase — status unmatched, held: site: tier S, never forced into a building footprint
- 100008908 Connor-Harold House — status unmatched, held: no defensible footprint (az8-3 sculptor/judge verified)
- 100009923 Windes, Dudley and Hope, Farmstead — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100010434 Grand Avenue Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100010859 The Olympus Condominiums — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100010872 Hayden Flour Mill — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100011210 Stoneman Road Military Trail Segment — status unmatched, held: site: tier S, never forced into a building footprint
- 100011259 Tal’-Wi-Wi Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100011361 Camelback 32 — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 10001166 Stubbs, Courtney and Hilda, House — status unmatched, held: no defensible footprint (az8-3 sculptor/judge verified)
- 11000151 Wickenburg, Henry, Pioneer Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 11000175 Tempe Butte — status unmatched, held: site: tier S, never forced into a building footprint
- 11000192 Sands Estate Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 11000567 Silk Stocking Neighborhood Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 11000631 el chaparral — status unmatched, held: NRHP point ~40km from building; no defensible footprint at point
- 11001072 Borden Homes Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 11001073 Glendale Gardens Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 11001074 Sage Acres Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 12000124 Sacred Heart Church — status unmatched, held: no defensible footprint (az8-4 sculptor/judge verified)
- 13000019 Stephens, C.P., DeSoto Six Motorcars — status unmatched, held: no defensible footprint (az8-4 sculptor/judge verified)
- 13000020 Tempe Double Butte Cemetery Pioneer Section — status unmatched, held: site: tier S, never forced into a building footprint
- 14000888 Moeur Park — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 14001081 Coffelt-Lamoreaux Homes Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 15000883 Date Palm Manor Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 15000884 Tomlinson Estates Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 16000722 Encanto-Palmcroft Historic District (Boundary Increase III) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000185 Pueblo Grande Ruin — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74000457 Taliesin West — status unmatched, held: Taliesin West complex; no single defensible building footprint forced
- 75000350 Park of the Canals — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 77000238 Painted Rocks — status unmatched, held: site: tier S, never forced into a building footprint
- 78000550 Phoenix Townsite — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80000763 Sahuaro Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80000765 Long, Samuel C., House — status unmatched, held: dismantled/rebuilt 1992; candidates are replacements, not historic fabric
- 81000136 Gillespie Dam Highway Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 81000137 1931 Tempe Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 81000138 Frankenberg House — status unmatched, held: dismantled/rebuilt 1992; candidates are replacements, not historic fabric
- 82002085 Phoenix Union High School Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83003452 Chelsea Place Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83003457 Concrete Block House — status unmatched, held: removed; footprint reassigned to surviving twin 83003455
- 83003475 Ellis-Shackelford House — status unmatched, held: NRHP point error ~0.8-1.1km; no defensible footprint at point
- 83003478 Kenilworth Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83003490 Roosevelt Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83003491 Portland Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83003492 Phoenix LDS Second Ward Church — status unmatched, held: no defensible church footprint
- 84000684 Elias-Rodriguez House — status unmatched, held: NRHP point error ~0.8-1.1km; no defensible footprint at point
- 84000696 Encanto--Palmcroft Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84000743 Tempe Concrete Arch Highway Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 85000055 Tempe Beach Stadium — status unmatched, held: structure: tier S, never forced into a building footprint
- 85000407 Redden, Lowell, House — status unmatched, held: no defensible footprint
- 85002043 Arizona Citrus Growers Association Warehouse — status unmatched, held: removed; no extant historic footprint
- 85002061 Hotel St. James — status unmatched, held: removed/demolished; no extant historic footprint
- 85002064 Lightning Delivery Co. Warehouse — status unmatched, held: removed/demolished; no extant historic footprint
- 85002893 Higuera Grocery — status unmatched, held: removed (Higuera Grocery); best candidate score 14.4, no convergence
- 85002896 Overland Arizona Co. — status unmatched, held: removed (Overland Arizona Co.); NRHP point in Arizona Financial Theatre footprint, wrong-building/replaced
- 86000206 Coronado Neighborhood Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86000265 Blount Addition Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86001582 MacLennan House — status unmatched, held: NRHP point error (UTM typo); zero candidates, no defensible footprint
- 86001596 Wickenburg Ice and Cold Storage — status unmatched, held: no footprint; likely demolished
- 87001430 Phoenix Homesteads Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88000212 Story, F. Q., Neighborhood Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88000384 Victoria Place Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88000558 Sun-Up Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88001598 Mormon Flat Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001599 Boulder Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001600 Fish Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001601 Lewis and Pranty Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001602 Pine Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001607 Gila Bend Overpass — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001615 Alchesay Canyon Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001658 Hassayampa River Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 90002099 Willo Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 91000982 Alhambra Hotel — status unmatched, held: no defensible footprint
- 91002029 Coronado Neighborhood Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92000670 Encanto--Palmcroft Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92000680 Glendale Townsite--Catlin Court Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92000839 Woodland Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92000847 Oakland Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92001013 Craig Mansion — status unmatched, held: no defensible footprint
- 92001050 Fort McDowell — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92001686 Kaler House — status unmatched, held: removed; no extant historic footprint
- 92001834 Story, F. Q., Neighborhood Historic District (Boundary Increase) — status unmatched, held: district record; census entry only, no single building footprint forced
- 93000744 Bethlehem Baptist Church — status unmatched, held: building absent; no footprint
- 94000461 Encanto--Palmcroft Historic District (Boundary Increase II) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94001481 Alvarado Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94001482 Del Norte Place Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94001483 Fairview Place Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94001484 Country Club Park Historic Subdivision — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94001485 Cheery Lynn Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94001486 Ashland Place Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94001526 Campbell, Clinton, House — status unmatched, held: removed; no extant historic footprint
- 94001527 Cisney, C. W., House — status unmatched, held: removed; no extant historic footprint
- 94001537 Stillwell, Judge W. H., House — status unmatched, held: Stillwell demolished/delisted; no extant historic footprint
- 95000743 Demountable Hangar — status unmatched, held: structure: tier S, never forced into a building footprint
- 95000744 Flagpole — status unmatched, held: object: tier S, never forced into a building footprint
- 95000745 Water Pump Station and Water Tower — status unmatched, held: structure: tier S, never forced into a building footprint
- 95000748 Ammo Bunker (S-1007) — status unmatched, held: structure: tier S, never forced into a building footprint
- 95000759 Ammo Bunker (S-1008) — status unmatched, held: structure: tier S, never forced into a building footprint
- 96001497 Willo Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 98000054 Idylwilde Park Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 98000322 Manistee Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 99000706 Evergreen Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 99000707 West Second Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 99000708 Wilbur Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
