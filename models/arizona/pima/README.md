# Pima County, Arizona — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `arizona-pima-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 202 · sculpt scripts: 82 · packages built: 82 · package failures: 0 · census refs without sculpt: 120
- Index counts: `{"entries": 202, "finished": 25, "held": 57, "queued": 0, "unmatched": 120, "publishableRefs": 25}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00001673](00001673/README.md) | Todd, Charles S., House | Tucson | `1edd83cf-1d65-4d45-809d-8ee9a634d201` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/4/3 = 3.60'}] |
| [02000033](02000033/README.md) | Arizona Daily Star Building | Tucson | `9a305503-0fdc-4d5e-a076-efd6ccf207b0` | held | PASS | 3.6 |
| [03000903](03000903/README.md) | El Paso and Southwestern Railroad Depot | Tucson | `9abdcd68-0c8f-4315-85a5-307f442d6777` | held | PASS | [{'label': 'Final', 'scores': '4/3/4/4/3 = 3.60'}] |
| [03000906](03000906/README.md) | Hotel Congress | Tucson | `4f515f94-91c7-409d-8ab8-9b09f424ac1e` | held | PASS | [{'label': 'Final', 'scores': '4/4/4/4/4 = 4.00'}] |
| [03000908](03000908/README.md) | Rialto Building | Tucson | `33dc8423-299c-4704-b343-8cdf77d09439` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/2 = 3.00'}] |
| [03000909](03000909/README.md) | Rialto Theatre | Tucson | `33dc8423-299c-4704-b343-8cdf77d09439` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/2 = 3.00'}] |
| [04001157](04001157/README.md) | Robles Ranch House | Robles Junction | `31e6160c-89fc-45f5-a0c1-fe8f5d21dbdd` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/4/3 = 3.60'}] |
| [04001347](04001347/README.md) | St. Philip's in the Hills Episcopal Church | Tucson | `4c57bd5a-7cfa-4642-bbf3-b056d64a7930` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/4/2 = 3.40'}] |
| [06000832](06000832/README.md) | Ramada House | Tucson | `b64f971b-3991-4881-9ee3-f59b13c7bd4d` | finished | PASS | 3.6 |
| [07001464](07001464/README.md) | Curley School | Ajo | `61bf44e3-471b-4cba-8043-e89737a7e9ac` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}] |
| [08000430](08000430/README.md) | Catalina American Baptist Church | Tucson | `65af797c-60ad-4bc6-9eed-e954550730b2` | held | PASS | [{'label': 'Final', 'scores': '4/4/4/3/4 = 3.80'}] |
| [09000960](09000960/README.md) | Gist Residence | Tucson | `72fea9e5-30db-4930-9aef-b5eb438f72eb` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/3 = 3.20'}] |
| [09001114](09001114/README.md) | Villa Catalina | Tucson | `6dc8f4b1-e072-4481-885d-7d60d7dddc26` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/3/3 = 3.40'}] |
| [100000705](100000705/README.md) | Catalina Foothills Estates Job 265 House | Tucson | `66d743c4-78cb-4df2-9c60-e83f2bbe7555` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/4/3 = 3.40'}] |
| [100001231](100001231/README.md) | Drexel House | Tucson | `aa85825b-d263-4316-9080-05b31a526940` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3.5/3.5/4 = 3.60'}] |
| [100001661](100001661/README.md) | Bauder, Jean and Paul, House | Tucson | `565699b7-364b-4324-8593-c80a241e8e1c` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [100001956](100001956/README.md) | Congdon, Stephen and Persis Hart Browne, House | Tucson | `be7f3dbd-0b55-422e-89fc-feec3962c2e9` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3/3.5/2.5 = 3.20'}] |
| [100003014](100003014/README.md) | Johnson, Donald S. and Elizabeth E., House | Tucson | `261b6311-8401-4568-8bd5-4998fe772354` | finished | PASS | 3.5 |
| [100003145](100003145/README.md) | Catalina Foothills Estates Job No. 399 House | Tucson | `83373358-f3c1-4dc0-b48e-71be975e1176` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3.5/3.5/3.5 = 3.40'}] |
| [100006082](100006082/README.md) | Viewpoint | Tucson | `39f807be-ce01-46a0-a777-f9e8f0657070` | finished | PASS | 3.5 |
| [100006883](100006883/README.md) | American Smelting and Refining Company Southwestern Department Headquarters | Tucson | `1e151a49-a1e2-40b3-aa8a-3a555c25fa53` | finished | PASS | 4.1 |
| [10000741](10000741/README.md) | First Joesler House | Tucson | `e0a448ad-7c77-4c34-883e-f4591e266bf7` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3.5/4/2 = 3.20'}] |
| [10000743](10000743/README.md) | Haynes Building | Tucson | `14c477bb-3d51-41da-a1af-242763001f64` | finished | PASS | 3.6 |
| [10000745](10000745/README.md) | Type A at 2101 E. Water St | Tucson | `b75b38ae-25df-4079-be46-b41260b7761a` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3.5/3.5/2.5 = 3.20'}] |
| [10000748](10000748/README.md) | Don Martin Apartment House | Tucson | `bf0371e6-ebee-4636-8c7c-c2323dd72bf9` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3.5/3.5/1.5 = 3.00'}] |
| [100007931](100007931/README.md) | Jacobson House | Tucson | `91f07a06-d6ba-49a1-9c65-d8b2663d6481` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3/3.5/4 = 3.40'}] |
| [100009580](100009580/README.md) | El Dorado Lodge | Tucson | `38b0aae4-0e43-4ce9-8fda-42f0656648bf` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2 = 3.20'}] |
| [100010265](100010265/README.md) | St. Michael and All Angels Episcopal Church | Tucson | `b693512a-f7ca-47fd-8c78-483347130a63` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/2 = 3.0'}] |
| [100012380](100012380/README.md) | Joesler-Loerpabel House | Tucson | `fe0caee8-5261-4ff8-a3f0-3ef0ce53d5c0` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/4/3 = 3.6'}] |
| [11000044](11000044/README.md) | Vail Post Office, Old | Vail | `3a0f5561-e1cd-4360-b0a3-05657478860a` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/3/3 = 3.4'}] |
| [11000299](11000299/README.md) | Gordon Residence | Tucson | `e7aefbc2-88a9-454a-9b94-d627a1dc89be` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.8'}] |
| [11000568](11000568/README.md) | Adams, James P. and Sarah, House | Tucson | `f8ea6950-8976-4feb-b306-f23422819e35` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/3/2 = 3.2'}] |
| [11000571](11000571/README.md) | Hall, Arthur C. and Helen Neel, House | Tucson | `f1c14259-db77-41c5-af74-43c02f4e42dc` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/4/1 = 3.2'}] |
| [11000572](11000572/README.md) | Hall, Lewis D.W., House | Tucson | `0e052d83-ddde-436e-97ec-50787e0784d5` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/4/2 = 3.4'}] |
| [11000575](11000575/README.md) | Van Schaick, Nellie Mae Kellogg, House | Tucson | `8e802be0-a0dc-4b7d-8a24-bd1c07ddfdfc` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/3/2 = 3.2'}] |
| [12000199](12000199/README.md) | Arivaca Schoolhouse | Arivaca | `182007fe-d6ef-452d-acf2-f4f672fbb95a` | held | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.6'}] |
| [12001101](12001101/README.md) | Anderson, Arthur Olaf and Helen S., House | Tucson | `5e4bf671-a9d2-4765-9b99-0df18041343b` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/4/3 = 3.6'}] |
| [12001108](12001108/README.md) | Woollen, Herbert and Irma, House | Tucson | `2b5c798b-4d6a-44da-978e-afaccb6bd301` | held | HELD | [{'label': 'Final', 'scores': '4/4/3/3/3 = 3.4'}] |
| [12001142](12001142/README.md) | Owen Homesite | Tucson | `91d14e7c-5d79-4eaf-80fa-00f3edc9c39d` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.8'}] |
| [12001143](12001143/README.md) | Tucson Medical Center | Tucson | `51fe1467-4126-4db6-b44d-1e63b6ffb61d` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.8'}] |
| [14000243](14000243/README.md) | U.S. Inspection Station--Sasabe, Arizona | Sasabe | `a6a662fa-1ab9-45c1-ab9b-011f8c813946` | finished | PASS | 3.8 |
| [14001231](14001231/README.md) | Shrine of Santa Rita in the Desert | Vail | `a7d0e788-c061-4d33-badb-7cf9b3b4dfda` | held | HELD | [{'label': 'Final', 'scores': '4/4/4/4/2 = 3.6'}] |
| [15000568](15000568/README.md) | Catalina Foothills Estates Apartments | Tucson | `b36a81e2-2617-4522-bfdc-bf901e5a773a` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/3/2 = 3.2'}] |
| [66000191](66000191/README.md) | San Xavier del Bac | Tucson | `12f6c270-81f4-4c2b-941d-bb45080e3855` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3.5/3.5/2 = 3.1'}] |
| [71000116](71000116/README.md) | Sosa--Carrillo--Fremont House | Tucson | `4a59829c-ac6d-4a9b-acbb-d8abcb462dfb` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/4 = 3.6'}] |
| [71000117](71000117/README.md) | Old Adobe Patio | Tucson | `9bc2a3dc-f7e2-4749-ab7a-63d045458181` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3 = 3.4'}] |
| [72000198](72000198/README.md) | Cordova House | Tucson | `cbeaaf14-fc3b-4506-9d04-e42726d3b74b` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3/3.5/2.5 = 3.2'}] |
| [72000199](72000199/README.md) | Old Main, University of Arizona | Tucson | `6c30db47-af88-40fc-8271-4378ed98c520` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3/3.5/3.5/4 = 3.5'}] |
| [74000460](74000460/README.md) | Velasco House | Tucson | `1f3abcdc-338c-4247-8087-087311391a05` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.5'}] |
| [75000169](75000169/README.md) | Manning Cabin | Tucson | `14fb996f-961d-4d24-9c4d-1b5bf93aa84e` | held | PASS | [{'label': 'Final', 'scores': '4/3.5/3.5/3.5/3 = 3.5'}] |
| [76000380](76000380/README.md) | Warner, Solomon, House and Mill | Tucson | `63c52a3d-6a0c-4e66-ab19-136ba96c92a7` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3/3/2.5 = 3.1'}] |
| [78000566](78000566/README.md) | Pima County Courthouse | Tucson | `8a57c11f-8be3-4195-a57f-1c6a3448d097` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2 = 3.2'}] |
| [78003367](78003367/README.md) | Post Trader's Store and Riallito House | Tucson | `f1b83830-de80-4317-a3d6-6c65fd7cd142` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3/3.5/2.5 = 3.2'}] |
| [78003368](78003368/README.md) | Post Trader's Storehouse | Tucson | `e4f67138-99bd-4fd3-bcab-ebf588911f0d` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3.5/3.5/2.5 = 3.2'}] |
| [78003369](78003369/README.md) | Quartermaster Storehouse | Tucson | `9b81b070-1560-4993-90ef-e894f553334d` | finished | PASS | [{'label': 'Final', 'scores': '4/3.5/3.5/3.5/3 = 3.5'}] |
| [79000421](79000421/README.md) | Manning, Levi H., House | Tucson | `2ddbdb5c-4efe-4618-8ebe-c2154689c1e1` | held | HELD | [{'label': 'Final', 'scores': '3/3.5/3.5/3.5/2 = 3.1'}] |
| [79000422](79000422/README.md) | Old Library Building | Tucson | `4ab4b25d-63f0-4f6b-90db-78f16bc75571` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2 = 3.2'}] |
| [79000423](79000423/README.md) | Ronstadt House | Tucson | `43f877b1-22e8-4148-97b1-6cee159ebaa1` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3.5/3/3 = 3.2'}] |
| [82001622](82001622/README.md) | Coronado Hotel | Tucson | `010da096-7c38-4f50-98c9-2d3e4a6e4f8d` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.5'}] |
| [82001663](82001663/README.md) | Cannon, Dr. William Austin, House | Tucson | `a623a327-a35b-4efd-9778-79b2b5aeae89` | held | PASS | [{'label': 'Final', 'scores': '4/3.5/3.5/3.5/3 = 3.5'}] |
| [82002090](82002090/README.md) | Smith, Professor George E. P., House | Tucson | `75c1b77f-4776-491c-aaf6-24c6fa075432` | finished | PASS | 3.5 |
| [83002995](83002995/README.md) | U.S. Post Office and Courthouse | Tucson | `66fc174a-63d9-475e-8512-7f6e72447b3b` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3/3.5/3/4.5 = 3.50'}] |
| [83003494](83003494/README.md) | University Heights Elementary School | Tucson | `6dcab0eb-1a21-4264-b88b-bf455c5c232b` | held | HELD | [{'label': 'Final', 'scores': '4/3.5/4/4/2.5 = 3.60'}] |
| [85000081](85000081/README.md) | Wright, Harold Bell, Estate | Tucson | `e8455a98-0828-4c55-8598-0bc6b73cb7ce` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [87002465](87002465/README.md) | Lemmon Rock Lookout House | Tucson | `75dc55d1-ad45-4b78-982c-8e9184a8f1ad` | finished | PASS | 3.8 |
| [88000240](88000240/README.md) | Arizona Inn | Tucson | `ede3345a-c48c-488b-9d0a-1813f56ae834` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/4/2 = 3.30'}] |
| [88002132](88002132/README.md) | Sabedra--Huerta House | Tucson | `0191e48b-5cfb-41aa-89e6-7b702d8c5fa5` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3/4/2.5 = 3.30'}] |
| [88002133](88002133/README.md) | Ronstadt--Sims Adobe Warehouse | Tucson | `67419f44-30e1-4a3c-a794-4fde537b5d15` | finished | PASS | 3.6 |
| [90001526](90001526/README.md) | Men's Gymnasium, University of Arizona | Tucson | `151c3951-4619-4672-a879-b17aa13c588a` | finished | PASS | [{'label': 'Final', 'scores': '4/3.5/4/4/4.5 = 4.00'}] |
| [91000900](91000900/README.md) | Matus, Antonio, House and Property | Tucson | `e3d34c64-909a-48cb-b990-4294d62ba4a7` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3/4/3 = 3.40'}] |
| [92000250](92000250/README.md) | Schwalen--Gomez House | Tucson | `db242b74-e3d1-45a6-bede-69db9c725feb` | finished | PASS | 3.7 |
| [92000252](92000252/README.md) | Dodson--Esquivel House | Tucson | `2859e2d8-2170-4257-a895-2f266736a650` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/4/2.5 = 3.40'}] |
| [92000253](92000253/README.md) | Boudreaux--Robison House | Tucson | `049e050e-cee8-4110-950b-51f32dc85952` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [92000254](92000254/README.md) | Copper Bell Bed and Breakfast | Tucson | `ce4e66e1-f482-44a6-9702-e852447cd04a` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/4/3.5/2.5 = 3.40'}] |
| [92000255](92000255/README.md) | Bray--Valenzuela House | Tucson | `b8d71b59-e225-46a4-b784-93c8291142de` | held | HELD | [{'label': 'Final', 'scores': '4/3.5/3.5/4/2.5 = 3.50'}] |
| [93000306](93000306/README.md) | San Pedro Chapel | Tucson | `b01dadf0-2220-4a3c-a297-0fbf409cfa10` | held | PASS | 3.7 |
| [93000529](93000529/README.md) | Lowell Ranger Station | Tucson | `aca41f0e-516a-470c-90eb-15ec4e873113` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3/3.5/2.5 = 3.10'}] |
| [94001181](94001181/README.md) | El Encanto Apartments | Tucson | `a09f8db7-371a-444f-818d-3642852fab78` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [94001196](94001196/README.md) | Santa Cruz Catholic Church | Tucson | `44e61498-b3f0-4e07-bd13-533680a6958d` | finished | PASS | 3.9 |
| [96000306](96000306/README.md) | Julian--Drew Building | Tucson | `9d043d41-08aa-45ec-9c32-4b0979a79db3` | held | PASS | 3.7 |
| [97000592](97000592/README.md) | USDA Tucson Plant Materials Center | Tucson | `d8f277d0-4996-495b-8a55-4f54a5d261dc` | held | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/4/3 = 3.50'}] |
| [98000052](98000052/README.md) | Greenway, John and Isabella, House | Ajo | `d84ab629-bd98-40dd-bcf2-71c3243bad9f` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 00001362 El Montevideo Neighborhood Residential Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 00001363 Sam Hughes Neighborhood Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 01000877 Ajo Townsite Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 01001173 Indian House Community Residential Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 03000316 Binghampton Rural Historic Landscape — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 03000317 Catalina Vista Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 03000318 Blenman--Elm Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 03000902 Arizona Hotel — status unmatched, held: no defensible footprint: nearest candidate 9.7m score 30.3
- 03000904 First Hittinger Block — status unmatched, held: no defensible footprint: nearest candidate 3.8m score 36.2
- 03000905 Fox Theatre — status unmatched, held: no defensible footprint: nearest candidate 15.7m score 24.3
- 03000907 J. C. Penney--Chicago Store — status unmatched, held: no defensible footprint: nearest candidate 1.0m score 39.0
- 03000910 Rebeil Block — status unmatched, held: no defensible footprint: nearest candidate 9.2m score 30.8
- 03000911 Valley National Bank Building — status unmatched, held: no defensible footprint: nearest candidate 10.7m score 29.3
- 04000258 Fox Commercial Building — status unmatched, held: no defensible footprint: nearest candidate 15.7m score 24.3
- 04001032 Pascua Cultural Plaza — status unmatched, held: site: tier S, never forced into a building footprint
- 04001072 Deep Well Ranch — status unmatched, held: no defensible footprint: nearest candidate 172.1m score 30.0
- 04001156 San Clemente Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 04001246 Agua Caliente Ranch Rural Historic Landscape — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 04001247 Empirita Cattle Ranch Rural Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 05001466 Winterhaven Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 06000932 DeGrazia Gallery in the Sun Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 07001335 El Montevideo Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 08000752 Feldman's Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 08000763 Barrio El Hoyo Historic District (Additional Documentation) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 09000371 Aldea Linda Residential Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 09000583 Barrio El Membrillo Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 09000668 Steam Pump Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100000591 Downtown Tucson Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 10000109 Tumamoc Hill Archeological District, The — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100001208 Miracle Mile Historic District (Additional Documentation) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100001230 Craig, George C., House — status unmatched, held: no candidate footprint within 300m of NRHP point
- 100001726 Fourth Avenue Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 10000201 Menlo Park Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100002476 Ferguson, George W., House — status unmatched, held: no candidate footprint within 300m of NRHP point
- 100003013 Dunbar, Paul Laurence, School — status unmatched, held: no defensible footprint: nearest candidate 357.2m score 0.0
- 100004292 Harrenstein, Dr. Howard Paul, House — status unmatched, held: no defensible footprint: nearest candidate 374.7m score 0.0
- 10000467 Indian Ridge Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100005226 Catalina Townhouses Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100005229 Sunshine Mile Historic District (Additional Documentation) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100006151 Broadmoor Historic District (Additional Documentation III) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100007293 Casitas de Castilian Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 10000740 Eleven Arches, The — status unmatched, held: no candidate footprint within 300m of NRHP point
- 100007418 Orchard River Garden Park — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 10000742 Gabel House — status unmatched, held: no candidate footprint within 300m of NRHP point
- 10000744 Hecker House — status unmatched, held: no candidate footprint within 300m of NRHP point
- 10000746 Type B at 2019 E. Water St — status unmatched, held: no candidate footprint within 300m of NRHP point
- 10000747 Caldwell, Erskine P., House — status unmatched, held: no candidate footprint within 300m of NRHP point
- 100009695 University of Arizona Campus Agricultural Center — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100009712 Barrio San Antonio — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100011979 Wilshire Heights Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 11000082 Wright, Harold Bell, Estates — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 11000480 Valley of the Moon — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 11000569 Corcoran, John P. and Helena S., House — status unmatched, held: no defensible footprint: nearest candidate 32.8m score 7.2
- 11000570 Fletcher, P.W., House — status unmatched, held: no defensible footprint: nearest candidate 384.7m score 0.0
- 11000573 McFadden, Phillip G. House — status unmatched, held: no defensible footprint: nearest candidate 324.4m score 0.0
- 11000682 Barrio Anita — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 11000683 Barrio Santa Rosa — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 11000760 Marist College Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 11001075 Rillito Race Track Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 12000241 Jefferson Park Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 12000296 Ghost Ranch Lodge — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 12000548 Tucson Veterans Administration Hospital Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 12001189 San Rafael Estates — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 12001190 Rincon Heights Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 13000545 Casa Juan Paisano — status unmatched, held: no defensible footprint: nearest candidate 46.5m score 30.0
- 14000949 Pie Allen Historic District (Boundary Decrease) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 15000569 Tucson Community Center Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 16000024 Wilson, Betty-Jean, House — status unmatched, held: no defensible footprint: nearest candidate 308.9m score 0.0
- 66000190 Desert Laboratory — status unmatched, held: no defensible footprint: nearest candidate 536.8m score 30.0
- 71000115 El Tiradito — status unmatched, held: site: tier S, never forced into a building footprint
- 75000354 Empire Ranch — status unmatched, held: site: tier S, never forced into a building footprint
- 76000378 Armory Park Historic Residential District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 76000379 El Presidio Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78000348 Gachado Well and Line Camp — status unmatched, held: no defensible footprint: nearest candidate 353.5m, adobe house/corral complex with no identifiable footprint
- 78000349 Victoria Mine — status unmatched, held: site: tier S, never forced into a building footprint
- 78000350 Growler Mine Area — status unmatched, held: site: tier S, never forced into a building footprint
- 78000351 Milton Mine — status unmatched, held: site: tier S, never forced into a building footprint
- 78000380 Bull Pasture — status unmatched, held: site: tier S, never forced into a building footprint
- 78000560 El Camino Del Diablo — status unmatched, held: structure: tier S, never forced into a building footprint
- 78000565 Barrio Libre (Additional Documentation) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78003358 Fort Lowell Park — status unmatched, held: site: tier S, never forced into a building footprint
- 78003359 Cavalry Corrals — status unmatched, held: site: tier S, never forced into a building footprint
- 78003360 Site No. HD 5-26 — status unmatched, held: site: tier S, never forced into a building footprint
- 78003361 Site No. HD 7-0A — status unmatched, held: site: tier S, never forced into a building footprint
- 78003362 Site Nos. HD 9-11/9-2 — status unmatched, held: site: tier S, never forced into a building footprint
- 78003363 Site No. HD 9-28 — status unmatched, held: site: tier S, never forced into a building footprint
- 78003364 Site Nos. HD 5-28/5-25 — status unmatched, held: site: tier S, never forced into a building footprint
- 78003365 Site No. HD 7-13 — status unmatched, held: site: tier S, never forced into a building footprint
- 78003366 Officer's Quarters — status unmatched, held: no defensible identity: buildings ruins per inventory (one fire-destroyed 1970), modern twin footprints rejected
- 78003370 Quartermaster's Corrals — status unmatched, held: site: tier S, never forced into a building footprint
- 78003372 Site No. HD 13-13 — status unmatched, held: site: tier S, never forced into a building footprint
- 78003373 Site No. HD 13-11 — status unmatched, held: site: tier S, never forced into a building footprint
- 78003374 Site No. HD 4-8A — status unmatched, held: site: tier S, never forced into a building footprint
- 78003375 Site Nos. HD 12-4/12-8 — status unmatched, held: site, NumCBldg 0; candidate list duplicates 78003369 (bogus/copied point, same GERS), no identifiable footprint
- 78003376 Site No. HD 13-4 — status unmatched, held: site, NumCBldg 0; parade-ground/schoolhouse/bakery site, candidates are modern storage buildings, rejected
- 80000771 El Conquistador Water Tower — status unmatched, held: structure: tier S, never forced into a building footprint
- 80004240 West University Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86001254 University of Arizona Campus Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86001322 Rillito Racetrack--Chute — status unmatched, held: structure: tier S, never forced into a building footprint
- 86001347 Iron Horse Expansion Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87002284 El Encanto Estates Residential Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88001642 Cienega Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001654 Fourth Avenue Underpass — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001655 Sixth Avenue Underpass — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001656 Stone Avenue Underpass — status unmatched, held: structure: tier S, never forced into a building footprint
- 88002131 Spring, John, Neighborhood Historic District — status unmatched, held: no defensible footprint: nearest candidate 9.2m score 60.8
- 88002963 Colonia Solana Residential Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 89001460 Feldman's Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 91001918 Southern Pacific Railroad Locomotive No. 1673 — status unmatched, held: object: tier S, never forced into a building footprint
- 92000251 Blixt--Avitia House — status unmatched, held: STATUS Removed in NRHP census; not sculpted
- 92000850 Colossal Cave Preservation Park Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92001234 Titan Missile Museum — status unmatched, held: structure/site complex (Titan Missile Museum), NumCBldg 0, census only
- 94000399 I'itoi Mo'o--Montezuma's Head and 'Oks Daha--Old Woman Sitting — status unmatched, held: site: tier S, never forced into a building footprint
- 94000426 Dos Lomitas Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94000493 Bates Well Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94001070 El Montevideo Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94001164 Hughes, Sam, Neighborhood Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 96000648 Pie Allen Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 96000754 Armory Park Historic Residential District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97000886 Tucson Warehouse Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
