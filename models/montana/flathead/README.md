# Flathead County, Montana — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `montana-flathead-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 116 · sculpt scripts: 109 · packages built: 109 · package failures: 0 · census refs without sculpt: 9
- Index counts: `{"entries": 116, "finished": 105, "held": 11, "queued": 0, "publishableRefs": 107}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000037](01000037/README.md) | Lincoln Creek Snowshoe Cabin | Glacier National Park, W. Glacier | `2aa3952c-e078-4341-a111-5dbb3509f091` | finished | unjudged-legacy | — |
| [01000116](01000116/README.md) | Harrison Lake Patrol Cabin | Glacier National Park | `dadd18da-f37f-4792-8d0e-34e6b80a20ba` | finished | unjudged-legacy | — |
| [02000567](02000567/README.md) | Swan River Community Hall | Swan River | `2828b06b-4ed3-4e58-9087-91c004f03565` | finished | unjudged-legacy | — |
| [02000766](02000766/README.md) | Great Northern Railway Passenger and Freight Depot and Division Office | Whitefish | `59ffd6c3-1c7c-4d0b-8ab1-7ff2e89e60ed` | finished | unjudged-legacy | — |
| [04001085](04001085/README.md) | First Presbyterian Church of Whitefish | Whitefish | `995c5d60-f733-4b3b-86a6-7f1177335d53` | finished | unjudged-legacy | — |
| [06000041](06000041/README.md) | Boles, Charles, House | Kalispell | `2a1e6b68-9d92-4cdc-8854-bbeb5371dac6` | finished | unjudged-legacy | — |
| [06000937](06000937/README.md) | Bruyer Granary | Kalispell | `c5d43719-d47c-4e6c-9a90-d873b12a6955` | finished | unjudged-legacy | — |
| [08001014](08001014/README.md) | Lake McDonald Lodge Coffee Shop | Lake McDonald, Glacier National Park | `bf02f8f7-f1c0-4c40-940c-4353dbe89c53` | finished | unjudged-legacy | — |
| [08001219](08001219/README.md) | Beck, Alice, Cabin | Lake McDonald | `ebbdab5f-6a69-4e33-9613-c4f05aed09fd` | finished | unjudged-legacy (independent review recorded, no verdict) | — |
| [08001222](08001222/README.md) | Greve's Tourist Cabins | Lake McDonald | `ebca07e5-7d95-48ad-a725-593e5ea2d060` | finished | unjudged-legacy (independent review recorded, no verdict) | — |
| [08001226](08001226/README.md) | Sherwood Lodge | West Glacier | `dd0576e4-d9eb-4010-84c0-6d89025254a5` | finished | unjudged-legacy | — |
| [100007131](100007131/README.md) | Kruse, Billy, Cabin | Polebridge | `b0ed7afa-fa8c-4f70-b2b7-f19bee9ace50` | finished | unjudged-legacy | — |
| [12000789](12000789/README.md) | Lockridge Medical Clinic | Whitefish | `42a1449a-1765-423d-9ef9-febbe2402272` | finished | unjudged-legacy | — |
| [75001083](75001083/README.md) | Conrad, Charles E., Mansion | Kalispell | `0ba8c52a-5b02-49bf-a805-0a1777b49666` | finished | unjudged-legacy | — |
| [78001685](78001685/README.md) | Belton Chalets | West Glacier | `c5e2e11e-bdc9-4830-b662-30a2f5491c16` | finished | unjudged-legacy | — |
| [80002414](80002414/README.md) | St. Richard's Church | Columbia Falls | `efd2078c-b697-4fbe-abf9-11550e23f31f` | finished | unjudged-legacy | — |
| [80002415](80002415/README.md) | Dean, A. J., House | Kalispell | `e0ee7971-4b1d-4447-85dc-b9da76bcd3b4` | finished | unjudged-legacy | — |
| [83001060](83001060/README.md) | Granite Park Chalet | West Glacier | `0a640338-fc73-4545-bf27-a7fc23068dfa` | finished | unjudged-legacy | — |
| [83001061](83001061/README.md) | Hornet Lookout | Flathead National Forest | `93283ba1-a4b4-445a-afd1-2f0db2948b09` | finished | unjudged-legacy | — |
| [84002465](84002465/README.md) | Bull Head Lodge and Studio | Apgar | `7b9a53f6-0049-4412-bb6b-9751b74d19f8` | finished | unjudged-legacy | — |
| [85003235](85003235/README.md) | Izaak Walton Inn | Essex | `b5a98058-f105-4f04-972f-6d07de800cc7` | finished | unjudged-legacy | — |
| [86000340](86000340/README.md) | Bowman Lake Patrol Cabin | West Glacier | `047b89eb-a3e0-4111-8624-8c9366c8964b` | finished | unjudged-legacy | — |
| [86000341](86000341/README.md) | Fielding Snowshoe Patrol Cabin | West Glacier | `58493e7a-24c8-44d9-a18d-0b713b9119ff` | finished | unjudged-legacy | — |
| [86000344](86000344/README.md) | Gunsight Pass Shelter | West Glacier | `db2bab72-d4af-4cac-ba74-aca4782c3d2d` | finished | unjudged-legacy | — |
| [86000346](86000346/README.md) | Huckleberry Fire Outlook | West Glacier | `a2b9762e-e73d-43e0-8e31-a273f5e84bb7` | finished | unjudged-legacy | — |
| [86000348](86000348/README.md) | Logan Creek Patrol Cabin | West Glacier | `8598a4ec-57a9-41a7-8175-b00e0e54246e` | finished | unjudged-legacy | — |
| [86000353](86000353/README.md) | Loneman Fire Lookout | West Glacier | `be274243-0e50-4c72-9d50-46ed3cc1d548` | finished | unjudged-legacy | — |
| [86000356](86000356/README.md) | Lower Nyack Snowshoe Cabin | West Glacier | `2a8b9c72-bdfa-4b04-96bf-4473cbe6284a` | held | held-unjudged-legacy | — |
| [86000357](86000357/README.md) | Numa Ridge Fire Lookout | West Glacier | `0539ffa5-e94b-4847-ba18-63b9a6c2c56c` | finished | unjudged-legacy | — |
| [86000361](86000361/README.md) | Quartz Lake Patrol Cabin | West Glacier | `679a993b-4bf2-4c19-95c1-34c4e0b9a52b` | finished | unjudged-legacy | — |
| [86000363](86000363/README.md) | Scalplock Mountain Fire Lookout | West Glacier | `ef39890e-42de-4f5b-8978-e93c625e4e2f` | finished | unjudged-legacy | — |
| [86000365](86000365/README.md) | Skyland Camp--Bowman Lake Ranger Station | West Glacier | `336e7434-0c2c-4959-a067-cb957e01c9c2` | finished | unjudged-legacy | — |
| [86000367](86000367/README.md) | Saint Mary Ranger Station | West Glacier | `b2c6adc1-bf8f-4fd1-8407-7bfce3e9f522` | finished | unjudged-legacy | — |
| [86000370](86000370/README.md) | Slide Lake-Otatso Creek Patrol Cabin and Woodshed | West Glacier | `ea5f742f-3d90-492f-aa18-9e5bb5a26a52` | finished | unjudged-legacy | — |
| [86000372](86000372/README.md) | Two Medicine General Store | West Glacier | `b7666c7b-dab2-4bf3-86dd-6c76d8b9ef4a` | finished | unjudged-legacy | — |
| [86000374](86000374/README.md) | Upper Kintla Lake Patrol Cabin | West Glacier | `e0e83911-b82e-4cfd-a75d-4439b9bd5191` | finished | unjudged-legacy | — |
| [86000376](86000376/README.md) | Upper Logging Lake Snowshoe Cabin | West Glacier | `976c4efb-8db9-4211-bae3-a6f146bb83d6` | finished | unjudged-legacy (independent review recorded, no verdict) | — |
| [86000377](86000377/README.md) | Upper Nyack Snowshoe Cabin | West Glacier | `1d609a8b-ba5e-4674-a102-990d4bc58628` | finished | unjudged-legacy | — |
| [86003673](86003673/README.md) | Ringleberg, Cornelius, House | Kalispell | `a16aa998-9cc8-4207-890e-ee262051b5d8` | finished | unjudged-legacy | — |
| [86003688](86003688/README.md) | Heaven's Peak Fire Lookout | West Glacier | `583221d5-78f5-4024-9bf0-72e45c6f2c7a` | finished | unjudged-legacy (independent review recorded, no verdict) | — |
| [86003689](86003689/README.md) | Pass Creek Snowshoe Cabin | West Glacier | `59c17a82-8ef5-42e3-ad5a-de099bf16902` | finished | unjudged-legacy | — |
| [86003691](86003691/README.md) | McCarthy Homestead Cabin | West Glacier | `8bf06a1a-ab6f-4276-aaa5-2ddd6e53c663` | finished | unjudged-legacy | — |
| [86003692](86003692/README.md) | Lower Logging Lake Snowshoe Cabin and Boathouse | West Glacier | `d2339c96-6ef7-466b-9940-232065a899a0` | finished | unjudged-legacy | — |
| [86003693](86003693/README.md) | Mount Brown Fire Lookout | West Glacier | `c82beaa9-d4c8-4ba6-b75b-d22085221cd2` | finished | unjudged-legacy | — |
| [86003694](86003694/README.md) | Swiftcurrent Fire Lookout | West Glacier | `f555ad2a-136e-42c1-b0c4-f555b8c33b7d` | finished | unjudged-legacy | — |
| [86003695](86003695/README.md) | Apgar Fire Lookout | West Glacier | `aa05111a-103d-46ff-94c2-7f50cfb70e3b` | finished | unjudged-legacy | — |
| [86003701](86003701/README.md) | Lower Park Creek Patrol Cabin | West Glacier | `d214497b-5d24-4035-a8df-ffa94e8c89bb` | finished | unjudged-legacy | — |
| [86003702](86003702/README.md) | Upper Park Creek Patrol Cabin | West Glacier | `acc2a5e6-9eca-4141-bfdc-77b7e2df4e43` | finished | unjudged-legacy | — |
| [87001198](87001198/README.md) | Keith, Harry C., House | Kalispell | `3861d0d2-424e-4fd9-bf94-25afde219ac6` | finished | unjudged-legacy | — |
| [88001093](88001093/README.md) | Schoenberger, Charlie, Homestead | Big Prairie | `5e5cbbce-373a-4a8e-9880-85e03e1e822c` | held | held-unjudged-legacy | — |
| [88001095](88001095/README.md) | McCarthy, Margaret, Homestead | Big Prairie | `8bf06a1a-ab6f-4276-aaa5-2ddd6e53c663` | finished | unjudged-legacy | — |
| [88001096](88001096/README.md) | Walsh's, Johnnie, Guest Lodge | Big Prairie | `f471e45e-b9a2-4d1a-9ce4-b7c4369b159f` | finished | unjudged-legacy | — |
| [89000765](89000765/README.md) | Cornelius Hedges Elementary School | Kalispell | `e1d58a16-6319-4fb7-ac72-ca41038fc589` | finished | unjudged-legacy | — |
| [90001204](90001204/README.md) | Taylor, Ray E., House | Whitefish | `5c31398a-7451-4915-a3b5-13d1d0d79e2b` | finished | unjudged-legacy (independent review recorded, no verdict) | — |
| [91000332](91000332/README.md) | Heller Building | Kalispell | `888c999b-83ff-49fe-adc8-9ba8689ddce7` | finished | unjudged-legacy | — |
| [94000869](94000869/README.md) | Alexander and Busey Houses | Kalispell | `8c7eb205-c7a0-4d40-b872-a47d8c34c49c` | finished | unjudged-legacy | — |
| [94000870](94000870/README.md) | Anderson Style Shop | Kalispell | `ea515664-9221-4c43-b65e-66ca5caaa748` | finished | unjudged-legacy (independent review recorded, no verdict) | — |
| [94000871](94000871/README.md) | Bader--Jaquette and Westwang Houses and Rental Property | Kalispell | `5f41470a-4cdd-4302-aebb-f88cb859294e` | finished | unjudged-legacy | — |
| [94000872](94000872/README.md) | Beaman House | Kalispell | `4474906c-3f52-4353-a2f4-cd2426ae8290` | finished | unjudged-legacy | — |
| [94000873](94000873/README.md) | Billsborough House | Kalispell | `a7d4aa1d-88ba-42d8-b66e-ac396e420f7a` | finished | unjudged-legacy | — |
| [94000874](94000874/README.md) | Boyd's Shop | Kalispell | `31ee7744-5f16-4fdc-879e-a2fe81a14967` | finished | unjudged-legacy | — |
| [94000875](94000875/README.md) | Brice Apartments | Kalispell | `4f31b1eb-0c63-413a-a2d6-348a32ddbf26` | finished | unjudged-legacy | — |
| [94000876](94000876/README.md) | City Water Department | Kalispell | `7f756414-070e-49a8-8348-7e31ae20dcdc` | finished | unjudged-legacy | — |
| [94000877](94000877/README.md) | Continental Oil Company Filling Station | Kalispell | `16912760-fe3b-4e74-847e-8563b27576fc` | finished | unjudged-legacy | — |
| [94000878](94000878/README.md) | Continental Oil Company Warehouse and Garage | Kalispell | `0b4243ff-3e60-4b0e-864d-1755ce1a9e5d` | finished | unjudged-legacy | — |
| [94000881](94000881/README.md) | Equity Supply Company Elevator and Creamery | Kalispell | `1b8a7223-b491-44f9-94e0-13a28656dbe1` | finished | unjudged-legacy | — |
| [94000882](94000882/README.md) | Federal Building | Kalispell | `8896236e-19f7-442a-8b0d-51f39caab819` | finished | unjudged-legacy | — |
| [94000883](94000883/README.md) | Ferguson House | Kalispell | `b7fa7ad3-3b42-4562-8e54-15cd0a363b11` | finished | unjudged-legacy | — |
| [94000884](94000884/README.md) | Fisher House | Kalispell | `aa28236c-51a9-4b50-aaff-284b22f8e96d` | finished | unjudged-legacy | — |
| [94000885](94000885/README.md) | Flathead Wholesale Grocery | Kalispell | `d9961953-87c2-4880-9061-55ea7cf0a2a0` | finished | unjudged-legacy | — |
| [94000886](94000886/README.md) | Gay, Edward, House | Kalispell | `44556bbd-9f5d-41d2-b32e-b503a93ce15a` | finished | unjudged-legacy | — |
| [94000887](94000887/README.md) | Gibson--Lebert House | Kalispell | `223e1a86-718f-4444-b60e-adbf084c0cd5` | finished | unjudged-legacy | — |
| [94000888](94000888/README.md) | Graham House | Kalispell | `3cfcd146-5d27-44fc-8905-dbc998432ff0` | finished | unjudged-legacy | — |
| [94000889](94000889/README.md) | Great Northern Railway Depot | Kalispell | `157a2862-3fa0-4a92-a3bc-b356a9649ded` | finished | unjudged-legacy | — |
| [94000890](94000890/README.md) | Gregg--Moses House | Kalispell | `ce6181b9-3ffe-4973-ac9d-fe4638e71003` | finished | unjudged-legacy | — |
| [94000891](94000891/README.md) | Hodgson House | Kalispell | `095ab33c-fe19-432f-ab29-cf9945c28a62` | finished | unjudged-legacy | — |
| [94000892](94000892/README.md) | Hotel Norden | Kalispell | `96e86cf8-b3e4-4f03-95d8-db50e063e72c` | finished | unjudged-legacy | — |
| [94000893](94000893/README.md) | Houtz House | Kalispell | `0a084818-706d-4292-bf3a-aeb6f3634b9e` | finished | unjudged-legacy | — |
| [94000894](94000894/README.md) | Johnson--Lee House | Kalispell | `8b75098f-531a-4086-bafc-ba6617279828` | finished | unjudged-legacy | — |
| [94000895](94000895/README.md) | Kalispell--American Laundry | Kalispell | `dd7bc128-c103-44b1-9cd9-aa361f274178` | finished | unjudged-legacy | — |
| [94000896](94000896/README.md) | Kalispell Flour Mill | Kalispell | `4c1a625f-2424-41f1-aca9-0279873ed62e` | finished | unjudged-legacy | — |
| [94000898](94000898/README.md) | Kalispell Monumental Company | Kalispell | `f40cc9d4-2f8e-4bd1-8e2e-b9e65ca251b8` | finished | unjudged-legacy | — |
| [94000899](94000899/README.md) | Kerr House | Kalispell | `44556bbd-9f5d-41d2-b32e-b503a93ce15a` | finished | unjudged-legacy | — |
| [94000900](94000900/README.md) | Leibig House | Kalispell | `5d85e609-3bef-4848-b545-55d22bf79faa` | finished | unjudged-legacy | — |
| [94000901](94000901/README.md) | Long House | Kalispell | `59d6139f-91d2-45df-a1af-95cc2456fedc` | finished | unjudged-legacy | — |
| [94000902](94000902/README.md) | McMannamy House and Rental Properties | Kalispell | `e8e76151-85a8-4e1c-8262-05d035c2d91a` | finished | unjudged-legacy | — |
| [94000903](94000903/README.md) | McGee House | Kalispell | `e5a23c3c-d2f2-45c3-a7d3-8dd8e86bb295` | finished | unjudged-legacy | — |
| [94000905](94000905/README.md) | Norwegian Evangelical Lutheran Church and Parsonage | Kalispell | `9ef2d611-4979-4a81-8272-40bb54c57cfc` | finished | unjudged-legacy | — |
| [94000906](94000906/README.md) | O'Neil Lumber Company Office | Kalispell | `0287a486-937a-4422-a96f-a59a178b7785` | finished | unjudged-legacy (independent review recorded, no verdict) | — |
| [94000907](94000907/README.md) | Reid--Kent House | Kalispell | `7f419e16-8d79-4a5b-8889-f6488575818f` | finished | unjudged-legacy | — |
| [94000908](94000908/README.md) | Rogers House | Kalispell | `9543ea5c-191f-463b-97d6-671e6d2d1e29` | finished | unjudged-legacy | — |
| [94000909](94000909/README.md) | Roose--Eckelberry House | Kalispell | `f4a69179-0577-4b9e-8b34-ae08ac968894` | finished | unjudged-legacy | — |
| [94000910](94000910/README.md) | Russell School | Kalispell | `fc2a3d65-d2fc-4f2c-8065-32fe6e1c3828` | finished | unjudged-legacy | — |
| [94000911](94000911/README.md) | Sauser--Mercord Building | Kalispell | `dd7cf471-aee4-4a99-8f8c-65083a775450` | finished | unjudged-legacy | — |
| [94000912](94000912/README.md) | Scandinavian Methodist Church | Kalispell | `44d5ef19-ce69-4511-a2a7-1cce606e7575` | finished | unjudged-legacy | — |
| [94000913](94000913/README.md) | Scott--Forhan House | Kalispell | `09b8a9a6-b50a-4a6d-a00f-064710c55b28` | finished | unjudged-legacy | — |
| [94000915](94000915/README.md) | Smith House | Kalispell | `4c4decf8-2e29-4a0b-b4da-ffc5d8b1ee15` | finished | unjudged-legacy | — |
| [94000916](94000916/README.md) | Snyder House | Kalispell | `7a69305e-3db3-46a6-94ad-8c4775a88010` | finished | unjudged-legacy | — |
| [94000917](94000917/README.md) | Thibodeau Electric Shop | Kalispell | `206412b5-865f-41b4-b168-5c0bc3436b36` | finished | unjudged-legacy | — |
| [94000918](94000918/README.md) | Thierwechter House | Kalispell | `eab3177e-3e40-45b0-9b53-3f9294663a9c` | finished | unjudged-legacy | — |
| [94000919](94000919/README.md) | Waggener & Campbell Funeral Home | Kalispell | `f7734276-1175-4723-9594-1310f144b370` | finished | unjudged-legacy | — |
| [94000920](94000920/README.md) | Walker House | Kalispell | `52419611-f881-4bb7-8310-c06684d48a83` | finished | unjudged-legacy | — |
| [94000922](94000922/README.md) | Woll House | Kalispell | `2eaefc66-40b2-4e1f-b897-0b8d7e806736` | finished | unjudged-legacy | — |
| [94001505](94001505/README.md) | Vance Lodge | Polebridge | `003b6772-1e4d-462e-b28c-2ea560dd949b` | finished | unjudged-legacy | — |
| [95001567](95001567/README.md) | Fish Creek Bay Boathouse | West Glacier | `cea477cf-0b47-4e84-a176-5d16dc55b6a1` | finished | unjudged-legacy | — |
| [95001581](95001581/README.md) | West Entrance Station | West Glacier | `cf0ac32a-bfb8-47f8-9294-265bcb86f37d` | finished | unjudged-legacy | — |
| [96000661](96000661/README.md) | Wurtz Homestead | Polebridge | `b20d158f-c8fc-41eb-b346-81ab8009bea2` | finished | unjudged-legacy | — |
| [99000458](99000458/README.md) | Porter Ranch Barn | Kalispell | `aea4c56e-8041-4e2d-add9-a6ad57fc9344` | finished | unjudged-legacy (independent review recorded, no verdict) | — |
| [99000777](99000777/README.md) | Coal Creek Patrol Cabin | West Glacier | `7a662e87-96e4-4a20-8b6d-ca04959c9b37` | finished | unjudged-legacy | — |

## Census refs without a sculpt script yet

- 100008041  — status held, held: No defensible footprint: address point at NRHP point has no building in latest Overture 2026-12-16.0, nearest Ford Cabin 278m is a different named building, nomination Text/Photos not digitized. Held unmatched census entry, no model file.
- 86000342  — status held, held: 0 buildings in 1km envelope in latest Overture 2026-12-16.0 despite Ford Creek Patrol Cabin place point 75m away. Held unmatched census entry, no model file.
- 88001092  — status held, held: 0 buildings in 1km envelope in latest Overture 2026-12-16.0; Miller homestead ruin complex unmapped. Held unmatched census entry, no model file.
- 88001094  — status held, held: 0 buildings in 1km envelope in latest Overture 2026-12-16.0; queue point duplicates Raftery 88001099; photos not digitized. Held unmatched census entry, no model file.
- 88001098  — status held, held: No footprint for Walsh Homestead residence in latest Overture 2026-12-16.0 (nearest 731m is Guest Lodge cluster claimed by 88001096). Held unmatched census entry, no model file.
- 88001099  — status held, held: 0 buildings in 1km envelope in latest Overture 2026-12-16.0; queue point duplicates Schoenberger 88001094. Held unmatched census entry, no model file.
- 98001365  — status held, held: No building within 1km of NRHP point in latest Overture 2026-12-16.0 (nearest 1003m, unnamed). Held unmatched census entry, no model file.
- 98001527  — status held, held: No defensible footprint in latest Overture 2026-12-16.0: nearest building 427m E, unnamed family-cabin cluster 448-490m with no name/address convergence for 35.5x37ft T-plan Wheeler Cabin. Held unmatched census entry, no model file.
- 99000778  — status held, held: 0 buildings in 1km envelope in latest Overture 2026-12-16.0. Held unmatched census entry, no model file.
