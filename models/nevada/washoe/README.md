# Washoe County, Nevada — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `nevada-washoe-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 83 · sculpt scripts: 63 · packages built: 0 · package failures: 0 · census refs without sculpt: 20
- Index counts: `{"entries": 83, "finished": 14, "held": 49, "queued": 0, "unmatched": 20, "publishableRefs": 14}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000341](00000341/README.md) | Withers Log House | Crystal Bay | `bd6b2db6-1928-40fd-b03f-5d8a1eb45b4c` | held | HELD | 3.3 |
| [01000587](01000587/README.md) | Bethel AME Church | Reno | `1aada9f4-3edf-457b-b7e6-34c57eb04a79` | finished | PASS | 3.7 |
| [02000874](02000874/README.md) | Barnard, W.E., House | Reno | `17630729-cb07-4ff1-ae02-757e79d3776f` | held | HELD | 3.3 |
| [02000875](02000875/README.md) | Greystone Castle | Reno | `d8f41a61-d014-4f1d-8c2f-8dfa33b2d5a6` | held | HELD | 3.4 |
| [02001277](02001277/README.md) | Nichols, Mary Lee, School | Sparks | `468977a5-8e9e-45cc-afe4-d170bfa3c709` | held | HELD | 3.2 |
| [03000416](03000416/README.md) | Field Matron's Cottage | Reno | `3a50c646-1a88-4ee4-bee0-70a14094ec66` | held | HELD | 3.4 |
| [03000417](03000417/README.md) | Patrick Ranch House | Reno | `89fdb853-53dc-4efc-bb28-51a89b790075` | held | HELD | 3.3 |
| [03000749](03000749/README.md) | Upson, Pearl, House | Reno | `bf699287-0302-487e-852c-66a65b437950` | finished | PASS | 3.5 |
| [03001510](03001510/README.md) | Garvey, Luella, House | Reno | `7778bf61-b621-4e46-a3bf-2bc9d5dd5330` | held | HELD | 3.1 |
| [04000298](04000298/README.md) | Wadsworth Union Church | Wadsworth | `c9bb253f-2e6b-4c9d-978a-8ee1b969ca2d` | held | HELD | 3.3 |
| [04000984](04000984/README.md) | Burke--Berryman House | Reno | `6a1a901c-52e9-411c-9d87-ff98b573dd72` | held | HELD | 3.4 |
| [04001528](04001528/README.md) | Pioneer Theater--Auditorium | Reno | `7c5630a4-e027-43e9-8e28-80228b9a945b` | finished | PASS | 3.6 |
| [05000470](05000470/README.md) | Miller--Rowe--Holgate House | Reno | `982a3640-1bc7-411d-ae71-791b48cbbc21` | finished | PASS | 3.6 |
| [05001121](05001121/README.md) | Kind, J. Clarence, House | Reno | `8208893f-376f-4bdc-9c13-75c8dc778c43` | finished | PASS | 3.5 |
| [06000895](06000895/README.md) | Robison House | Sparks | `cfc779dd-f598-4ba6-be4b-6b7825615b3d` | held | HELD | 3.3 |
| [07001013](07001013/README.md) | Bank of Sparks | Sparks | `a3f3bd9c-daf8-44c3-a594-9544a1485e1a` | finished | PASS | 3.5 |
| [08000511](08000511/README.md) | Veterans of Foreign Wars Building | Reno | `1a250a23-396c-4d0c-8ba2-a98f59e3e3b2` | held | HELD | 3.3 |
| [100005599](100005599/README.md) | Trinity Episcopal Cathedral | Reno | `5b2b5616-99dd-4849-8d92-89146a838c94` | finished | PASS | 3.7 |
| [100006290](100006290/README.md) | Federal Building and U.S. Courthouse | Reno | `03ea08e2-710d-4066-8be6-c640525e682e` | held | HELD | 3.3 |
| [100007430](100007430/README.md) | St. Thomas Aquinas Cathedral Complex | Reno | `c9946e97-be29-4189-a7a8-9bd571f93500` | finished | PASS | 3.6 |
| [100010950](100010950/README.md) | Black Springs Volunteer Firehouse | Reno | `a344fc76-9101-456f-a645-07825d911832` | finished | PASS | 3.6 |
| [100012625](100012625/README.md) | Bethel AME Parsonage | Reno | `624894e0-1704-42ed-b628-2cac56a64126` | held | HELD | 3.3 |
| [11000255](11000255/README.md) | Galena Creek Schoolhouse | Reno | `7f71f7bf-05f3-483c-b629-98eb1044daad` | finished | PASS | 3.6 |
| [13000011](13000011/README.md) | Washoe County Library | Reno | `87a49e4a-2c9a-44d6-9e04-bbbb695de8fc` | held | HELD | 3.3 |
| [66000459](66000459/README.md) | Newlands, Senator Francis G., House | Reno | `77ab5350-903a-4654-9d48-f1ec699ea79e` | held | HELD | 3.3 |
| [72000767](72000767/README.md) | Lake Mansion | Reno | `e1882f37-e624-4ebc-9c20-34555d27d9a7` | finished | PASS | 3.6 |
| [74001150](74001150/README.md) | Old Winters Ranch/Winters Mansion | Carson City | `6552efda-cb96-4058-a86c-e335c90ff856` | held | HELD | 3.4 |
| [74001152](74001152/README.md) | Morrill Hall, University of Nevada/Reno | Reno | `3013cf4f-e8fa-43a4-a4b5-3a07e842ee32` | held | HELD | 3.4 |
| [76001143](76001143/README.md) | Bowers Mansion | Reno | `565a4d4a-3474-4f82-9582-1fbf4fb870b7` | finished | PASS | 3.6 |
| [77000841](77000841/README.md) | Mount Rose Elementary School | Reno | `77c504d7-89c4-4a22-adaa-1231a3d3a06f` | held | HELD | 3.2 |
| [79001465](79001465/README.md) | Hawkins House | Reno | `ae9be868-e35a-40d2-a1a7-bd57fbda38a8` | held | HELD | 3.4 |
| [80002469](80002469/README.md) | Nevada-California-Oregon Railroad Depot | Reno | `52389c69-5663-466e-a68c-11990bba15e2` | held | HELD | 3.2 |
| [80002470](80002470/README.md) | Rainier Brewing Company Bottling Plant | Reno | `eae5051e-9d30-4422-8982-9432cba86a53` | held | HELD | 3.2 |
| [82003258](82003258/README.md) | MacKay School of Mines Building | Reno | `afa66ece-2473-4241-8674-2bfd313f0363` | held | HELD | 3.4 |
| [83001113](83001113/README.md) | 20th Century Club | Reno | `8569c60b-6965-4a4d-8b85-7a69ddb64227` | held | HELD | 2.9 |
| [83001115](83001115/README.md) | First United Methodist Church | Reno | `31b4fe39-6bff-4038-a519-d551ee52ecb1` | held | HELD | 2.8 |
| [83001117](83001117/README.md) | Graham, William J., House | Reno | `54599754-759f-4890-8da1-e12b6186ba90` | held | HELD | 3.2 |
| [83001118](83001118/README.md) | Humphrey House | Reno | `a1bba2b5-4d26-423a-a680-f7db32ed0b94` | held | HELD | 3.4 |
| [83001119](83001119/README.md) | Levy House | Reno | `c1372b91-3006-4a09-9ef9-c5496a044e86` | held | HELD | 3.3 |
| [83001120](83001120/README.md) | Neveda-California-Oregon Railway Locomotive House and Machine Shop | Reno | `5d3c8d15-f332-4c2e-853e-98d63afff10f` | held | HELD | 3.1 |
| [83001121](83001121/README.md) | Nortonia Boarding House | Reno | `1d7b0fd9-632e-43f2-a06f-65abd7760cc5` | held | HELD | 2.9 |
| [83001122](83001122/README.md) | Twaddle Mansion | Reno | `4e7b8240-ab46-4d1d-b0b5-a3f41e101869` | held | HELD | 2.9 |
| [83001123](83001123/README.md) | Tyson House | Reno | `1a50d7c1-9bd3-4082-9eba-bfd02ff37bcc` | held | HELD | 3.3 |
| [84002077](84002077/README.md) | Burke, Charles H., House | Reno | `a9207fdf-e5eb-4939-b60b-bf58a7c17b9f` | held | HELD | 3.0 |
| [84002078](84002078/README.md) | El Cortez Hotel | Reno | `ff34e620-32f6-4a8a-95ee-562a9a5bc8c5` | held | HELD | 2.9 |
| [84002079](84002079/README.md) | Giraud, Joseph, House | Reno | `edd211ff-bf31-4b83-8c04-215442391c94` | held | HELD | 3.2 |
| [84002080](84002080/README.md) | McCarthy-Platt House | Reno | `830d809f-0e4f-432a-9a0a-a25ec4e3fc30` | held | HELD | 2.9 |
| [85002406](85002406/README.md) | McKinley Park School | Reno | `6a1c8d2b-70c0-4d77-a67d-899e94507d1e` | held | HELD | 3.1 |
| [86002254](86002254/README.md) | Washoe County Courthouse | Reno | `2a35086a-aeb1-4c12-ab14-f36ea6e636f2` | held | HELD | 3.0 |
| [86002256](86002256/README.md) | Riverside Hotel | Reno | `24051f53-5136-425a-b012-c73fe988d10a` | held | HELD | 3.1 |
| [87001472](87001472/README.md) | Gray, Joseph H., House | Reno | `3d400773-1b14-4431-92d3-8f4c34eecab5` | held | HELD | 3.0 |
| [90000135](90000135/README.md) | US Post Office--Reno Main | Reno | `d4680dd2-094f-4623-b725-3f344f891bc8` | finished | PASS | 3.5 |
| [92000116](92000116/README.md) | Washoe County Library--Sparks Branch | Sparks | `4b9a6032-d0fa-4ec6-b70e-c7d00338b5e8` | held | HELD | 3.1 |
| [92001257](92001257/README.md) | California Building | Reno | `755db039-5378-45e3-b197-84518b83494e` | finished | PASS | 3.5 |
| [92001700](92001700/README.md) | Immaculate Conception Church | Sparks | `6b396728-ccbe-4884-972a-b26d39ee28d3` | held | HELD | 3.1 |
| [93000683](93000683/README.md) | Southside School | Reno | `0ec9d1c7-bd47-412a-9f97-33488ad8b166` | held | HELD | 3.1 |
| [93000690](93000690/README.md) | Veteran's Memorial School | Reno | `e598976f-004f-492c-aeb2-ea1205ec09a0` | held | HELD | 3.0 |
| [94000551](94000551/README.md) | Cal-Vada Lodge Hotel | Crystal Bay | `cdd45a09-03fa-45e6-8225-e500c3c0a550` | held | HELD | 3.0 |
| [94001148](94001148/README.md) | Fleischmann Atmospherium Planetarium | Reno | `eba5b2bc-4801-4e86-b34e-bb83d6ff862b` | held | HELD | 2.8 |
| [94001471](94001471/README.md) | Brown, Peleg, Ranch | Reno | `a21810ec-fd44-45cf-bd54-d368c3d1d80e` | held | HELD | 3.2 |
| [98001303](98001303/README.md) | Landrum's Hamburger System No. 1 | Reno | `057f1c06-70b4-4870-bedf-824252623463` | held | HELD | 3.3 |
| [99000267](99000267/README.md) | Frey Ranch | Reno | `8d24b9c3-dd03-40fb-9cc2-e00e28308fe5` | held | HELD | 3.1 |
| [99000939](99000939/README.md) | First Church of Christ, Scientist | Reno | `f96d9e2a-7888-40d6-9067-ce3eeeaba1b0` | held | HELD | 3.1 |

## Census refs without a sculpt script yet

- 00000337 Peavine Ranch — status unmatched, held: no defensible footprint: nearest candidate 435.4m score 0.0
- 00000339 Nystrom Guest House — status unmatched, held: no defensible footprint: nearest candidate 38.4m score 1.6
- 00000340 Twaddle--Pedroli Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 00001207 Whittell Estate — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 03001508 Alpha Tau Omega Fraternity House — status unmatched, held: no candidate footprint within 300m of NRHP point
- 12000929 Reno Southern Pacific Railroad Depot — status unmatched, held: no defensible footprint: nearest candidate 0.0m score 90.0
- 16000912 Newlands Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74001151 Billinghurst, Benson Dillon, House — status unmatched, held: demolished; candidates are casino/oversize blocks
- 78001729 Glendale School — status unmatched, held: no defensible footprint: nearest candidate 149.9m score 15.0
- 79001466 Alamo Ranchhouse — status unmatched, held: no defensible footprint: nearest candidate 225.8m score 0.0
- 80002471 Virginia Street Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 81000385 Gerlach Water Tower — status unmatched, held: structure: tier S, never forced into a building footprint
- 81000387 1872 California-Nevada State Boundary Marker — status unmatched, held: object: tier S, never forced into a building footprint
- 83001114 Borland--Clifford House — status unmatched, held: no defensible footprint: nearest candidate 37.5m score 2.5
- 83001116 Francovich House — status unmatched, held: no defensible footprint: nearest candidate 7.1m score 32.9
- 84000086 Pincolini Hotel — status unmatched, held: no defensible footprint: nearest candidate 473.8m score 0.0
- 85002428 Cliff, Walter, Ranch District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86002257 Reno National Bank--First Interstate Bank — status unmatched, held: no defensible footprint: nearest candidate 15.5m score 24.5
- 86002258 Vachina Apartments--California Apartments — status unmatched, held: no defensible footprint: nearest candidate 15.5m score 24.5
- 87000135 University of Nevada Reno Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
