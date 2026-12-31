# New Castle County, Delaware — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `delaware-new_castle-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 409 · sculpt scripts: 203 · packages built: 203 · package failures: 0 · census refs without sculpt: 206
- Index counts: `{"entries": 409, "finished": 165, "held": 38, "queued": 3, "unmatched": 203, "publishableRefs": 165}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03000238](03000238/README.md) | Delaware Trust Building | Wilmington | `bc5e2019-6663-4816-9e2e-44107665a786` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3.5/2.5 = 3.0'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.3'}] |
| [03000240](03000240/README.md) | Delaware Academy of Medicine | Wilmington | `ded3b656-6fbb-42eb-bbb0-d5e70159d42c` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/4 = 3.6'}] |
| [03001386](03001386/README.md) | Liston Range Front Lighthouse | Bay View Beach | `a4870325-8a51-40c5-bda0-e15d4e568729` | finished | PASS | [{'label': 'Final', 'scores': '4/3.5/4/3.5/4 = 3.8'}] |
| [04001077](04001077/README.md) | Holladay--Harrington House | Greenville | `cff35528-a788-43a3-aec1-9311da4999b9` | finished | PASS | [{'label': 'Final', 'scores': '3/3.5/3.5/4/3.5 = 3.4'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4/3.5 = 3.6'}] |
| [05000601](05000601/README.md) | Air Service, Inc. Hangar at Bellanca Airfield | New Castle | `0c01f93c-cb4c-427e-bb6b-326313b62ad2` | finished | PASS | [{'label': 'Final', 'scores': '4/3.5/3.5/3.5/4 = 3.7'}] |
| [06000145](06000145/README.md) | Foord & Massey Furniture Company Building | Wilmington | `d08feb89-5417-4ead-a71b-032e29ed553f` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3/3.5/3.5/4 = 3.5'}] |
| [06000282](06000282/README.md) | Wilmington Club | Wilmington | `42b991f8-c1bf-45ef-9d53-8c246ec037ac` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/3.5/3.5/4.0 = 3.8'}] |
| [100000843](100000843/README.md) | Holly Oak | Claymont | `aaaef97b-a94c-465c-a496-de221881912d` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/4.0 = 3.6'}] |
| [100000844](100000844/README.md) | Jackson--Wilson House | Wilmington | `d338746d-7785-4253-a1cd-18df74a91603` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/4.0/3.5 = 3.6'}] |
| [100000872](100000872/README.md) | George Read, II, House | New Castle | `e7de5ab9-853b-4898-89ca-9a7a48420b6d` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/4.0/3.5/3.5 = 3.8'}] |
| [100002770](100002770/README.md) | Homestead Hall | Townsend | `a97eb303-37d0-4e48-ab19-5f3229d166e1` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/3.5/3.5/4.0 = 3.8'}] |
| [100004079](100004079/README.md) | Taylor's Bridge School | Townsend | `22c8c358-1b70-4412-8c56-9e53acabb0dc` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4.0/3.5/3.5/3.5 = 3.6'}] |
| [100004513](100004513/README.md) | Parker's Dairy Palace | New Castle | `3c96877a-8d6d-49d2-8352-22f06a2805df` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.0/3.0 = 3.3'}, {'label': 'Re-Judge', 'scores': '3.5/4/3.5/3.5/3 = 3.5'}] |
| [100006071](100006071/README.md) | St. Nicholas Ukrainian Catholic Church | Wilmington | `e9a90f4d-8ff7-4e33-abb6-9414e6ddc20d` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/3.5/3.5/3.5 = 3.7'}] |
| [100006887](100006887/README.md) | African Union Church and Cemetery of Iron Hill | Newark | `9c2e7cb6-d998-4d02-9b9a-5728c42ec480` | finished | PASS | [{'label': 'Final', 'scores': '4.0/3.5/3.0/3.0/4.0 = 3.6'}] |
| [100008081](100008081/README.md) | Dauneport House | Wilmington | `edba9407-4409-4268-8732-b9d7b895550f` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/3.5/3.5/3.5 = 3.7'}] |
| [100010113](100010113/README.md) | Scott A.M.E. Zion Church | Wilmington | `cc187651-e781-4d0b-871d-d51590307bb8` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.5/3.5/3.0/2.5 = 3.1'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/4/3.5/3 = 3.5'}] |
| [100010936](100010936/README.md) | Compton Park Apartments | Wilmington | `0ebcf858-5db9-4bc7-82ce-4195fc906ba1` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.5/3.5/3.5/3.5 = 3.4'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/4.0/3.5/3.5 = 3.6'}] |
| [100012038](100012038/README.md) | Mitchell-Biden House | Newark | `0a8cdd69-ca25-4476-a9aa-886cb0ee192b` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/3.5/4.0/4.5 = 4.0'}] |
| [11000697](11000697/README.md) | Water Witch Steam Fire Engine Company No. 5 | Wilmington | `6e9581fc-92a6-4aa9-950c-89524c01ad10` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.5/3.5/4.0/3.0 = 3.4'}, {'label': 'Re-Judge', 'scores': '3.5/3.0/3.5/4.0/3.0 = 3.4'}] |
| [11000844](11000844/README.md) | Carswell, Stuart Randall & Pricilla Kellogg, House | Newark | `6da85b7d-12bc-4d8c-9d6e-aa2f160892e9` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.0/3.0/3.5/3.0 = 3.2'}, {'label': 'Re-Judge', 'scores': '3.5/3.0/3.0/4.0/3.0 = 3.3'}] |
| [15000977](15000977/README.md) | Grantham-Edwards-McComb House | New Castle | `23b0e7fb-f51e-4fed-8ca9-3826ae820c36` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/3.5/4.0/4.5 = 4.0'}] |
| [66000261](66000261/README.md) | Holy Trinity | Wilmington | `9988390d-119e-4321-848c-671f29d1322c` | finished | PASS | [{'label': 'Final', 'scores': '4.0/3.5/3.5/3.0/3.5 = 3.5'}] |
| [67000004](67000004/README.md) | Corbit-Sharp House | Odessa | `dd5c15fd-7142-41f2-9ee3-7b8273fd1ccd` | finished | PASS | [{'label': 'Final', 'scores': '4.5/4.0/4.0/4.0/4.5 = 4.2'}] |
| [71000225](71000225/README.md) | Robinson House | Claymont | `04f6f934-f0d8-428b-994c-bb9e4b3833ca` | held | HELD | [{'label': 'Final', 'scores': '2.5/3.0/3.0/4.0/2.5 = 3.0'}, {'label': 'Re-Judge', 'scores': '3.5/3.0/3.5/4.0/3.0 = 3.4'}] |
| [71000226](71000226/README.md) | Fort Delaware on Pea Patch Island | Delaware City | `955b60bd-3546-4beb-a670-18adb8fdb56f` | held | HELD | [{'label': 'Final', 'scores': '3.0/2.5/2.5/3.5/3.0 = 2.9'}, {'label': 'Re-Judge', 'scores': '3.5/3.0/3.0/3.0/3.0 = 3.1'}] |
| [71000228](71000228/README.md) | Buena Vista | St. Georges | `20e770ee-77ba-40b1-8ed7-6164070ad11c` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.0/3.5/3.5/3.0 = 3.2'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/4.0/3.5/3.0 = 3.5'}] |
| [71000232](71000232/README.md) | Starr House | Wilmington | `f1828fd2-81eb-44e8-bdc5-414663f19b0f` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.0/3.0/3.5/2.5 = 3.0'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.3'}] |
| [72000285](72000285/README.md) | New Castle County Court House | New Castle | `1c072e48-9dc2-43f4-a059-0b627a6b6062` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.5'}] |
| [72000287](72000287/README.md) | Rotheram Mill House | Newark | `7f7a2dc2-ae4d-41a3-93ea-227434a4f125` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/4.0 = 3.60'}] |
| [72000290](72000290/README.md) | Hale-Byrnes House | Stanton | `b328ddaf-da28-40a4-99eb-762b94883336` | finished | PASS | [{'label': 'Final', 'scores': '4.0/3.5/3.5/3.5/4.5 = 3.80'}] |
| [72000292](72000292/README.md) | Lombardy Hall | Wilmington | `be8335f7-3064-4461-94e4-e5597644d397` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/4.0/4.0 = 3.70'}] |
| [72000294](72000294/README.md) | Masonic Hall and Grand Theater | Wilmington | `e1bc1dff-1b3b-40b1-b708-8784cc84fbb4` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.5/3.0/3.0/4.5 = 3.40'}, {'label': 'Re-Judge', 'scores': '3.5/4.0/3.5/3.5/4.5 = 3.80'}] |
| [72000296](72000296/README.md) | Walker's Mill and Walker's Bank | Wilmington | `8cb16613-3f9b-4410-b22c-bdcf8c583633` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.5/3.5/3.0/3.0 = 3.30'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/4.0/3.5/3.0 = 3.50'}] |
| [72001597](72001597/README.md) | England House and Mill | Newark | `ae876511-af7f-4c8c-9028-46566610d9c0` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.5/3.5/3.5 = 3.40'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [73000508](73000508/README.md) | Darley House | Claymont | `247597d9-0f5f-43de-bf10-8fc4052a233d` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.5/3.5/3.5/2.5 = 3.2'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/4.0/3.5/3.0 = 3.5'}] |
| [73000513](73000513/README.md) | Greenbank Historic Area | Marshallton | `3d92342c-85b7-4664-a23f-d4e40b197cc1` | held | HELD | [{'label': 'Final', 'scores': '2.5/3.0/2.5/3.5/2.5 = 2.8'}, {'label': 'Re-Judge', 'scores': '3.5/3.0/3.0/3.5/2.5 = 3.1'}] |
| [73000514](73000514/README.md) | Cochran Grange | Middletown | `da4ba9ec-fa45-4a81-a3f4-ed9813a532db` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.5/3.0/3.5/2.5 = 3.1'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.0 = 3.4'}] |
| [73000517](73000517/README.md) | Naudain, Arnold S., House | Middletown | `4769b48b-9442-41bc-9650-fcead1bbc7a5` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4.0/3.5/3.5/3.5 = 3.6'}] |
| [73000521](73000521/README.md) | Glebe House | New Castle | `ae125512-f8c3-418c-879d-bf67dbc064c6` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.5/3.0/3.0/2.5 = 3.0'}, {'label': 'Re-Judge', 'scores': '3.5/3.0/3.5/3.0/3.0 = 3.2'}] |
| [73000523](73000523/README.md) | Lesley-Travers Mansion | New Castle | `bae26296-99b3-43af-a9e1-b68432b38255` | held | HELD | [{'label': 'Final', 'scores': '2.5/3.0/2.5/3.5/3.0 = 2.90'}, {'label': 'Re-Judge', 'scores': '3.5/3.0/3.0/3.5/3.0 = 3.20'}] |
| [73000524](73000524/README.md) | Stonum | New Castle | `168a51d0-a1d5-47b3-84ac-baebe550f0ae` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/3.5/3.5/4.0 = 3.80'}] |
| [73000527](73000527/README.md) | Welsh Tract Baptist Church | Newark | `906d7ea5-587b-400f-bdb7-f129f91c9378` | finished | PASS | [{'label': 'Final', 'scores': '3.0/4.0/3.0/2.5/3.5 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.0/4.0/3.5/3.5/3.5 = 3.50'}] |
| [73000529](73000529/README.md) | Mermaid Tavern | Newark | `8caff83f-a73b-426c-afae-ee589b30a192` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.5/3.0/3.0/3.5 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.0/3.5/3.5 = 3.40'}] |
| [73000530](73000530/README.md) | Mill Creek Friends Meetinghouse | Newark | `bb3fe636-3d77-4c55-bde3-471bddb85950` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/3.5/3.0/3.5 = 3.60'}] |
| [73000536](73000536/README.md) | Williams House | Odessa | `4c66eb6d-985b-434b-b42c-e9f97a9b497a` | finished | PASS | [{'label': 'Final', 'scores': '3.0/4.0/3.5/3.0/3.5 = 3.40'}, {'label': 'Re-Judge', 'scores': '3.5/4.0/4.0/3.5/3.5 = 3.70'}] |
| [73000537](73000537/README.md) | Augustine Beach Hotel | Port Penn | `b1c97d09-5a4f-4869-a14e-fc993ff11eb8` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.5/3.0/3.5 = 3.3'}, {'label': 'Re-Judge', 'scores': '4.0/3.5/3.5/4.0/3.5 = 3.7'}] |
| [73000538](73000538/README.md) | Dilworth House | Port Penn | `d60a6794-7441-4f0e-a8eb-dac2a8b072a8` | held | HELD | [{'label': 'Final', 'scores': '3.0/2.5/3.0/2.0/3.5 = 2.8'}, {'label': 'Re-Judge', 'scores': '3.5/3.0/3.5/3.5/3.5 = 3.4'}] |
| [73000540](73000540/README.md) | Clearfield Farm | Smyrna | `d96d8959-157a-40fb-8056-1ed9df216ebc` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.0/3.5/3.0 = 3.3'}, {'label': 'Re-Judge', 'scores': '4.0/3.5/3.5/3.5/3.0 = 3.5'}] |
| [73000542](73000542/README.md) | Sutton House | St. Georges | `31855857-62a1-463c-a206-3450fde47d4d` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.0/2.0/4.0 = 3.2'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4.0/4.0 = 3.7'}] |
| [73000545](73000545/README.md) | Huguenot House | Taylors Bridge | `8cef2cc2-3bbd-494d-b557-39e5ab8623fa` | held | HELD | [{'label': 'Final', 'scores': '3.0/2.5/3.0/2.0/2.5 = 2.6'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4.0/2.5 = 3.4'}] |
| [73000551](73000551/README.md) | Woodstock | Wilmington | `d1456d62-bcb2-4f5d-9dc8-0578d538f245` | finished | PASS | [{'label': 'Final', 'scores': '3.5/2.5/3.0/3.5/3.5 = 3.2'}, {'label': 'Re-Judge', 'scores': '4.0/4.0/3.5/4.0/3.5 = 3.8'}] |
| [74000601](74000601/README.md) | La Grange | Glasgow | `80c3441c-7de0-4c90-a9fc-e638f1f84bda` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4.0/3.5/4.0/3.0 = 3.6'}] |
| [74000602](74000602/README.md) | Broom, Jacob, House | Montchanin | `195e2685-fc12-4a23-b96d-cfbf6f754242` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.5'}] |
| [74000603](74000603/README.md) | Laurel | Wilmington | `7f176924-4ac0-4204-831b-f3bc6788594c` | held | HELD | [{'label': 'Final', 'scores': '3.0/2.5/2.5/3.0/2.5 = 2.7'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.0/3.5/2.5 = 3.2'}] |
| [74000604](74000604/README.md) | Old Customshouse | Wilmington | `6d517083-ec19-4335-b9c0-0ede3737d27f` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/4.0/4.0/2.5 = 3.7'}, {'label': 'Re-Judge', 'scores': '4.0/4.0/4.0/4.0/3.5 = 3.9'}] |
| [74000605](74000605/README.md) | Old Town Hall | Wilmington | `0155765c-7f10-4213-969c-edc88d4e51ef` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4.0/3.5/3.5/4.0 = 3.7'}] |
| [76000573](76000573/README.md) | Academy of Newark | Newark | `dea38ec9-80f3-45c4-ae3b-99e055ef67e3` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.5/3.0/3.5/3.5 = 3.3'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.5'}] |
| [76000575](76000575/README.md) | Brindley Farm | Wilmington | `55ace96e-601e-4cdd-a602-cc0c97b26cb8` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4.0/3.5/3.5/4.0 = 3.7'}] |
| [76000577](76000577/README.md) | Friends Meetinghouse | Wilmington | `9bc6df10-ee50-45b5-969e-03a69da92fd8` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/4.0/3.5/3.5 = 3.8'}] |
| [76000579](76000579/README.md) | Rockwood | Wilmington | `6bb55ce9-89fc-4a9b-9d12-a3bc109b334e` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.5/3.0/3.5/3.5 = 3.3'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.5'}] |
| [76000580](76000580/README.md) | St. Mary of the Immaculate Conception Church | Wilmington | `309ade27-a3d2-4b22-9b05-8c61115be69f` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4.0/3.5/3.5/4.0 = 3.7'}] |
| [76000581](76000581/README.md) | Wilmington Amtrak Station | Wilmington | `da78cba9-bdbd-431f-b1db-4b3c79f87273` | finished | PASS | [{'label': 'Final', 'scores': '2.5/3.5/3.0/3.5/3.0 = 3.10'}, {'label': 'Re-Judge', 'scores': '3.5/4.0/3.5/3.5/3.0 = 3.50'}] |
| [77000386](77000386/README.md) | Amstel House | New Castle | `a3cb82fa-b28b-436b-8a0d-df6ee4c44c18` | finished | PASS | [{'label': 'Final', 'scores': '3.0/4.5/4.0/4.0/3.0 = 3.70'}] |
| [78000894](78000894/README.md) | Public School No. 29 | Hockessin | `82d855e7-fdcf-4885-8565-056f3334c84d` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.5/2.5/4.0/3.0 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/4.0/3.5/4.0/3.0 = 3.60'}] |
| [78000895](78000895/README.md) | Maples | Middletown | `dd661be5-8782-4ab1-85aa-3496e2dcd124` | finished | PASS | [{'label': 'Final', 'scores': '2.5/3.5/3.5/3.5/2.5 = 3.10'}, {'label': 'Re-Judge', 'scores': '3.5/4.0/3.5/3.5/3.5 = 3.60'}] |
| [78000898](78000898/README.md) | Rumsey Farm | Middletown | `14bb142f-d703-4860-b8be-b902b69b82c6` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4.0/3.5/4.0/3.5 = 3.70'}] |
| [78000901](78000901/README.md) | Dean, Joseph, & Son Woolen Mill | Newark | `f743f791-c8a8-4f39-bff5-bafc9e72715a` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/3.5/3.5/4.0 = 3.8'}] |
| [78000904](78000904/README.md) | Hazel Glen | Port Penn | `7bdeed32-827d-436a-ba7e-f7bec01c082c` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.5/3.5/3.0 = 3.3'}, {'label': 'Re-Judge', 'scores': '3.5/4.0/4.0/4.0/3.0 = 3.7'}] |
| [78000908](78000908/README.md) | Biddle House | St. Georges | `a3013b19-3761-43fb-a341-d699bd8a0d77` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.0/3.5/3.5 = 3.4'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.5'}] |
| [78000909](78000909/README.md) | Augustine Paper Mill | Wilmington | `8e279c8a-3593-4f7d-9990-7d9e5367671d` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.0/4.0/3.0 = 3.3'}, {'label': 'Re-Judge', 'scores': '4.0/3.5/3.5/4.0/3.5 = 3.7'}] |
| [78000911](78000911/README.md) | Pyle, Howard, Studios | Wilmington | `700af75f-7442-4cb4-a9af-768693908a8c` | finished | PASS | [{'label': 'Final', 'scores': '3.0/2.5/2.5/3.5/2.5 = 2.8'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/4.0/3.5/3.0 = 3.5'}] |
| [78000913](78000913/README.md) | Garrett Snuff Mill | Yorklyn | `5c0ccb18-2b38-461d-b36f-e8ad2b6fff25` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.0/3.0/4.0/2.0 = 3.0'}, {'label': 'Re-Judge', 'scores': '2.5/3.5/3.5/3.5/2.0 = 3.0'}] |
| [79000633](79000633/README.md) | Glynrich | Wilmington | `e6731bbf-91a0-4e1a-8b37-88118b4b1803` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/3.5/3.5/4.0 = 3.8'}] |
| [79000634](79000634/README.md) | Harlan and Hollingsworth Office Building | Wilmington | `853dcad8-2056-43cf-ab3a-8603c97f3c81` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.0/3.5/4.5 = 3.6'}] |
| [79000636](79000636/README.md) | Schoonover, Frank E., Studios | Wilmington | `7c3ef31e-ff7c-4791-a2c7-54945e9bb24b` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/3.5/3.5/3.5 = 3.7'}] |
| [79000638](79000638/README.md) | U.S. Post Office, Courthouse, and Customhouse | Wilmington | `b0243563-99bd-4a83-b0cf-b8482b7afed0` | finished | PASS | [{'label': 'Final', 'scores': '4.0/3.5/3.5/3.5/4.0 = 3.7'}] |
| [79000639](79000639/README.md) | Woodward Houses | Wilmington | `a7deeaf8-33b9-42dc-b2e2-cd2a55808522` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4.0/3.5/3.0/3.5 = 3.5'}] |
| [79003104](79003104/README.md) | Lewden, John, House | Christiana | `ddac2a27-7bc9-4b83-9020-a38c78f0864d` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.5/4.0/3.0 = 3.4'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4.0/3.0 = 3.5'}] |
| [79003441](79003441/README.md) | Greenbank Historic Area (Boundary Increase) | Marshallton | `b9a19778-5603-4a51-9895-215e17c9841e` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.5/4.0/3.0 = 3.4'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4.0/3.0 = 3.5'}] |
| [80000933](80000933/README.md) | Monterey | Odessa | `b35f0699-f13e-4a9a-8b65-3fd02a1fafcd` | finished | PASS | [{'label': 'Final', 'scores': '4.0/3.5/4.0/3.5/3.5 = 3.7'}] |
| [80000934](80000934/README.md) | Fleming House | Smyrna | `bfa4e6a8-6c19-4cfb-a077-fa99e0228fc0` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.5/3.5/4.5/3.0 = 3.5'}] |
| [80000935](80000935/README.md) | Logan House | Wilmington | `a421b1cb-1a5c-4ed9-8c29-afce80e5011b` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.5'}] |
| [80000938](80000938/README.md) | Rodney Court | Wilmington | `7b1e7317-7112-4720-b8ad-fb36aae7591f` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4.0/3.5/4.0/4.5 = 3.9'}] |
| [82001024](82001024/README.md) | St. Hedwig's Roman Catholic Church | Wilmington | `bba79124-1581-44f8-99e2-e00d4ea8b474` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.0 = 3.4'}, {'label': 'Re-Judge', 'scores': '3.5/4.0/3.5/3.5/3.0 = 3.6'}] |
| [82001028](82001028/README.md) | Postles House | Wilmington | `4f22f829-49fa-4ccd-bf43-717ca1101b81` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/4.0/3.5/4.0 = 3.7'}] |
| [82001029](82001029/README.md) | Young, William, House | Rockland | `2da8940f-cf58-4957-b758-be0616e73e85` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/3.5/3.5/3.5 = 3.7'}] |
| [82002324](82002324/README.md) | Ivyside Farm | Claymont | `09ffc87a-8755-4497-9170-a66c7ce4507c` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.0/3.5/4.0 = 3.5'}] |
| [82002326](82002326/README.md) | Fairview | Delaware City | `c6884e59-48f5-4da2-8880-ada4b95164dc` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.5/3.0/4.0 = 3.4'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/4.0 = 3.6'}] |
| [82002328](82002328/README.md) | Dragon Run Farm | Kirkwood | `a427801b-95e7-4447-ba55-ed6b9e49b1db` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.5/4.0/4.5 = 3.7'}] |
| [82002329](82002329/README.md) | Old Cann Mansion House | Kirkwood | `741ff1f1-6ff6-4482-830a-2effe07cba05` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.5/3.0/3.0/3.0 = 3.1'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.0/3.5/3.0 = 3.3'}] |
| [82002330](82002330/README.md) | Old Post Office | Kirkwood | `e2daa00b-3d4e-4b98-8bcb-50dd93407e66` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.5/3.0/3.5/4.0 = 3.4'}, {'label': 'Re-Judge', 'scores': '4.0/3.5/3.5/3.5/4.0 = 3.7'}] |
| [82002331](82002331/README.md) | Point Farm | Kirkwood | `fed1e185-5a53-446f-b79a-a8a0dcd76e67` | held | HELD | [{'label': 'Final', 'scores': '2.5/3.0/3.0/3.5/2.0 = 2.8'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.0/2.5 = 3.2'}] |
| [82002334](82002334/README.md) | Aetna Hose, Hook and Ladder Company Fire Station No. 2 | Newark | `e6f34764-5f98-4441-8220-831e31c87ab4` | held | HELD | [{'label': 'Final', 'scores': '2.5/3.0/3.0/3.5/2.5 = 2.9'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.0 = 3.4'}] |
| [82002339](82002339/README.md) | Curtis Mansion | Newark | `ee564a45-4146-44f6-bd28-5dad4a69c640` | finished | PASS | [{'label': 'Final', 'scores': '2.5/3.0/3.0/3.5/3.0 = 3.0'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.5'}] |
| [82002340](82002340/README.md) | Curtis Paper Mill Workers' Houses | Newark | `6751c36b-7350-4ad0-9712-e2161bfbde49` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.0/3.5/3.5 = 3.3'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.5'}] |
| [82002341](82002341/README.md) | Deer Park Hotel | Newark | `fbe8f602-dada-4a99-ab1e-f411b8c0f34a` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.5/3.0/3.5/3.5 = 3.3'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.0/3.5/3.5 = 3.4'}] |
| [82002342](82002342/README.md) | George Evans House | Newark | `0c7f94bb-6282-4116-be46-2f8cf389e28f` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/4.0 = 3.6'}] |
| [82002343](82002343/README.md) | Exchange Building | Newark | `63498f48-fe3d-4617-92c8-a649fb10f6cd` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.5/3.0/3.5/3.5 = 3.3'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.5'}] |
| [82002344](82002344/README.md) | Memorial Hall | Newark | `3ac08df4-b64e-43c5-a03f-49937cb37933` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.0/3.0/3.5/3.5 = 3.3'}, {'label': 'Re-Judge', 'scores': '3.5/3.0/3.5/3.5/3.5 = 3.4'}] |
| [82002345](82002345/README.md) | Newark Opera House | Newark | `a92360a7-ea4d-4f03-bd70-6e609d6f9d85` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.5/3.0/4.0/3.5 = 3.4'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4.0/3.5 = 3.6'}] |
| [82002346](82002346/README.md) | Newark Passenger Station | Newark | `33b633a0-65bb-435d-adc6-71e0ef219c39` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.0/2.5 = 3.2'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.5'}] |
| [82002348](82002348/README.md) | Old Newark Comprehensive School | Newark | `6c790247-509b-41e3-b57c-d33092727e17` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.0/3.5/2.5 = 3.2'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.0 = 3.4'}] |
| [82002349](82002349/README.md) | St. John the Baptist Roman Catholic Church | Newark | `822fd9a6-7215-4d88-b952-2beb093a1d7c` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/3.5/3.5/3.0 = 3.6'}] |
| [82002351](82002351/README.md) | Wilmington Trust Company Bank | Newark | `4f6878a0-b00d-4e33-ba2a-4263de2bfb55` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.0/3.5 = 3.4'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4.0/2.5 = 3.4'}] |
| [82002353](82002353/README.md) | Old St. Paul's Methodist Episcopal Church | Odessa | `7d925411-6325-438f-96a9-f7e32420e3b8` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.5/3.0/3.0/2.0 = 2.9'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.0/3.5/4.0 = 3.5'}] |
| [82002354](82002354/README.md) | Bloomfield | St. Georges | `6c1a6827-46be-43f3-8ae1-2802866772b7` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/3.5/3.5/3.5 = 3.7'}] |
| [82002355](82002355/README.md) | Casperson, W., House | St. Georges | `a31aed17-8e23-4b31-a810-e78b140e5279` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/3.5/4.0/3.5 = 3.8'}] |
| [82002356](82002356/README.md) | Linden Hill | St. Georges | `a3f74b7b-34fc-4b94-b7d9-eb45859e1ffa` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/3.5/3.5/3.5 = 3.7'}] |
| [82002357](82002357/README.md) | St. Georges Cemetery Caretaker's House | St. Georges | `ecfb6efd-c7ed-40f2-9e8d-ff0002ba4eff` | finished | PASS | [{'label': 'Final', 'scores': '4.5/3.5/3.5/3.5/4.0 = 3.8'}] |
| [82002359](82002359/README.md) | Vernacular Frame House | St. Georges | `fa3b0031-2810-4239-9e6c-575dcdcda868` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.0/3.5/3.5/3.0 = 3.4'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.0 = 3.4'}] |
| [83001337](83001337/README.md) | Lore, Charles B., Elementary School | Wilmington | `e7b0cc1e-24de-43c6-b889-bc8d8a7d5d51` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/4.0/3.5/3.5 = 3.8'}] |
| [83001339](83001339/README.md) | St. Mary's School | Wilmington | `4109a019-243c-4d36-a74d-b6bc3d28d17c` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3.5/4/3 = 3.7'}] |
| [83001340](83001340/README.md) | Stewart, James, Jr., House | Christina | `c0bd2289-ca33-48b0-a2b7-46747d608dac` | finished | PASS | [{'label': 'Final', 'scores': '4/3.5/3.5/4/3 = 3.6'}] |
| [83001341](83001341/README.md) | Steel, James, House | Newark | `b3258ab7-e291-4a35-8358-239536e2d0a6` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4/3.5/3.5/3 = 3.5'}] |
| [83001343](83001343/README.md) | Head of Christiana United Presbyterian Church | Newark | `d50a1149-4452-41a6-b6b7-63821a1e7a26` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/4/3 = 3.5'}] |
| [83001344](83001344/README.md) | Bell Farmhouse | Newark | `090ec224-db4d-4c5d-9896-46bc06476230` | finished | PASS | [{'label': 'Final', 'scores': '4/3.5/3.5/3.5/3.5 = 3.6'}] |
| [83001346](83001346/README.md) | Blue Hen Farm | Newark | `0c47d9a4-2a02-42ea-ae68-b79ca3fb3eb5` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3.5/4/3 = 3.7'}] |
| [83001347](83001347/README.md) | Deer Park Farm | Newark | `c1d464fb-b2b5-46ac-a7d9-8e9c7e09e95c` | finished | PASS | [{'label': 'Final', 'scores': '2.5/3.5/3.5/4.0/2.5 = 3.2'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4.0/3.0 = 3.5'}] |
| [83001348](83001348/README.md) | Allen, Charles, House | Christina | `42d88866-bb58-477c-aba1-0637dc92dec3` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4.0/3.5/2.5/3.5 = 3.4'}, {'label': 'Re-Judge', 'scores': '3.5/4.0/3.5/3.5/3.5 = 3.6'}] |
| [83001384](83001384/README.md) | Anderson House | Newark | `5ebf2894-8926-4d4d-8862-319617344554` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.0/4.0 = 3.5'}] |
| [83001386](83001386/README.md) | Belmont Hall | Newark | `0550684a-cb20-4dfc-a179-97301c7e6967` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.0/4.0/3.5 = 3.5'}] |
| [83001388](83001388/README.md) | Carpenter-Lippincott House | Centreville | `e7da367f-4c1d-425a-9829-950de836ca7f` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.5/3.5/4.0 = 3.5'}] |
| [83001389](83001389/README.md) | Chambers House | Newark | `965ad363-eb23-4e13-91f6-91f04ffd0e32` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.5/3.5/3.5/2.5 = 3.2'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.0 = 3.4'}] |
| [83001390](83001390/README.md) | Joseph Chandler House | Centreville | `85e749ca-8bc6-41fd-977b-6da006d24d11` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/3.5/3.5/4.0 = 3.8'}] |
| [83001392](83001392/README.md) | John Evans House | Newark | `96198ec9-3080-4a93-aa86-598950f0bf2f` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.5/3.5/3.0 = 3.3'}, {'label': 'Re-Judge', 'scores': '4.0/3.5/3.5/3.5/3.0 = 3.5'}] |
| [83001393](83001393/README.md) | Grace United Methodist Church | Wilmington | `6668be75-d724-4e2b-a1da-84bcbb091987` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.3'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.0 = 3.5'}] |
| [83001395](83001395/README.md) | Green Mansion | Newark | `ddca5fa7-cea6-4d8d-a0cc-1df641bc42c6` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.0/2.5 = 3.2'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.0/3.0 = 3.3'}] |
| [83001397](83001397/README.md) | Samuel Lindsey House | McClellandville | `e17d48c6-1257-49b2-ba3d-f2e5c13bc28f` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4.0/3.5/3.5/3.5 = 3.6'}] |
| [83001398](83001398/README.md) | Meteer Store House | Newark | `1e06ac3d-0463-457d-8b94-a0295d577ea7` | finished | PASS | [{'label': 'Final', 'scores': '4.0/3.5/3.5/3.5/4.0 = 3.7'}] |
| [83001399](83001399/README.md) | Morrow, James, House | Newark | `be8763ce-c925-40b4-961d-465cea752969` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.5/3.0/3.5/3.0 = 3.2'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.0/3.5/3.5 = 3.4'}] |
| [83001401](83001401/README.md) | New Castle Leather Raw Stock Warehouse | Wilmington | `27cb0a8a-962a-4aef-ae37-cc52a88f8e6b` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4.0/3.5/3.5/4.0 = 3.7'}] |
| [83001402](83001402/README.md) | Old Fort Church | Christiana | `e6487b0a-6828-4648-a690-a179bc087170` | held | HELD | [{'label': 'Final', 'scores': '2.5/3.0/3.0/3.5/2.5 = 2.9'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.0/3.5/3.0 = 3.3'}] |
| [83001403](83001403/README.md) | Phillips, Thomas, Mill Complex | Newark | `b046793b-2a8f-472f-8017-7f601136ed6e` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.0/2.5/3.0/3.5 = 3.1'}, {'label': 'Re-Judge', 'scores': '3.5/3.0/3.0/3.5/3.5 = 3.3'}] |
| [83001404](83001404/README.md) | Rhodes Pharmacy | Newark | `421a0d8e-4a42-4678-8d14-db53b7b85989` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.0/3.5/4.0 = 3.5'}] |
| [83001407](83001407/README.md) | Wesley M.E. Church | McClellandville | `310776cb-7634-46f8-929b-d95063e21bdf` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.0/3.5/3.5 = 3.4'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.5'}] |
| [84000263](84000263/README.md) | St. Georges Presbyterian Church | St. Georges | `277d3173-e441-42e3-886f-5d183a1947a9` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.0/4.0/4.0 = 3.60'}] |
| [84000453](84000453/README.md) | Public School No. 19 | Wilmington | `d556aee5-422d-4e71-bf73-25a45f4e479b` | finished | PASS | [{'label': 'Final', 'scores': '2.5/3.0/3.0/4.0/3.5 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.0/4.0/3.5 = 3.60'}] |
| [84000845](84000845/README.md) | Mount Lebanon Methodist Episcopal Church | Wilmington | `9e340532-b6ef-43fa-b68b-3a54697e4578` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.5/3.5/4.0/3.0 = 3.40'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4.0/3.0 = 3.50'}] |
| [84000851](84000851/README.md) | St. Anthony's Roman Catholic Church | Wilmington | `b9bf7ca3-8e1d-4342-ba0e-9c0fa8d851e2` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.5/3.0/4.0/2.5 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.0/4.0/3.5 = 3.50'}] |
| [84000855](84000855/README.md) | Trinity Episcopal Church | Wilmington | `4c9a7e3e-eae5-4729-a9ab-0de3f324a3aa` | held | HELD | [{'label': 'Final', 'scores': '2.5/3.5/3.5/4.0/2.5 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4.0/2.5 = 3.40'}] |
| [85000148](85000148/README.md) | Crosby and Hill Building | Wilmington | `edf367fb-ae9b-430e-bbb6-c17d36aaefe9` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.0/3.5/3.5/2.5 = 3.10'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.0/2.5 = 3.30'}] |
| [85000149](85000149/README.md) | Delmarva Power and Light Building | Wilmington | `16d5bbba-bb69-4ff5-be4b-5d51066e1383` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.5/3.0/3.5/2.5 = 3.1'}, {'label': 'Re-Judge', 'scores': '4.0/3.5/3.5/3.5/4.5 = 3.8'}] |
| [85000150](85000150/README.md) | Govatos'/McVey Building | Wilmington | `bdafb092-61d1-42f8-a0f2-fb06e9632207` | finished | PASS | [{'label': 'Final', 'scores': '4.0/3.5/3.0/3.5/4.5 = 3.7'}] |
| [85000152](85000152/README.md) | Keil, Max, Building | Wilmington | `9a95758d-63b7-4734-9927-9ce19799cafe` | finished | PASS | [{'label': 'Final', 'scores': '4.0/3.5/3.0/2.5/4.5 = 3.5'}, {'label': 'Re-Judge', 'scores': '4.0/3.5/3.0/3.5/4.5 = 3.7'}] |
| [85000153](85000153/README.md) | Keil, Max, Building | Wilmington | `a9ab9781-477e-435a-b2da-6f3a0b750333` | finished | PASS | [{'label': 'Final', 'scores': '4.0/3.0/3.5/3.0/4.5 = 3.6'}] |
| [85000155](85000155/README.md) | Reynold's Candy Company Building | Wilmington | `2b5c0a12-8bb8-430a-9900-d9f2f63506f9` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/3.5/3.5/4.5 = 3.90'}] |
| [85000156](85000156/README.md) | Schagrin, Charles, Building | Wilmington | `f4cddbbe-fbc6-4653-bfb1-18d5c51ae858` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4.0/4.0/3.5/3.0 = 3.60'}] |
| [85000157](85000157/README.md) | Townsend, Henry, Building | Wilmington | `a21afbb9-d204-4a46-96c9-caca45141a9e` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/3.5/3.5/4.0 = 3.80'}] |
| [85000158](85000158/README.md) | Wilmington Savings Fund Society | Wilmington | `9fae5002-87d7-40c1-b00b-800c9a760dc2` | finished | PASS | [{'label': 'Final', 'scores': '4.0/3.5/4.0/4.0/4.5 = 4.0'}] |
| [85000309](85000309/README.md) | Howard High School | Wilmington | `64112a6e-0c89-4533-872b-e7403d3c65e4` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.5/3.0/2.5/3.0 = 3.0'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.0/3.5/4.0 = 3.5'}] |
| [85000310](85000310/README.md) | Talley, William, House | Wilmington | `271d1e8f-6404-449d-ac7f-aa17537cc5c1` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4.0/3.5/3.0/3.5 = 3.5'}] |
| [85002107](85002107/README.md) | Rosedale | Middletown | `39f6bae1-8033-4fca-aad6-86b760db9fdb` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.5/3.5/3.5/3.0 = 3.3'}, {'label': 'Re-Judge', 'scores': '3.5/4.0/3.5/4.0/3.0 = 3.6'}] |
| [85002111](85002111/README.md) | Misty Vale | Odessa | `ef7e7678-4add-4fe8-92cd-9d592ca1a314` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/4.0/3.5 = 3.6'}] |
| [85002117](85002117/README.md) | Vail, A. M., House | Odessa | `b89b9efd-6b9c-47d1-b062-365043a44d2e` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.5/3.0/3.5/3.0 = 3.2'}, {'label': 'Re-Judge', 'scores': '3.5/4.0/3.5/3.5/3.0 = 3.5'}] |
| [85003190](85003190/README.md) | Braunstein's Building | Wilmington | `405e012d-56ca-46de-afbb-8b7c7e534752` | finished | PASS | [{'label': 'Final', 'scores': '4.0/2.5/3.5/4.0/4.5 = 3.70'}, {'label': 'Re-Judge', 'scores': '4.0/4.0/3.5/4.0/4.5 = 4.00'}] |
| [85003191](85003191/README.md) | Main Office of the New Castle Leather Company | Wilmington | `dcc265c2-1ece-47ff-8282-83d6ddd1efb7` | finished | PASS | [{'label': 'Final', 'scores': '3.5/2.5/3.0/4.0/4.5 = 3.5'}, {'label': 'Re-Judge', 'scores': '3.5/4.0/3.5/4.0/4.5 = 3.9'}] |
| [85003527](85003527/README.md) | Okolona | Middletown | `d80c5228-1510-4601-b896-f73020eda17e` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4/3.5/4/4 = 3.8'}] |
| [86001314](86001314/README.md) | Stewart, James, House | Glasgow | `f6c1933c-2a2e-4af0-b5aa-15c373195092` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4.5/3.5 = 3.6'}] |
| [86002917](86002917/README.md) | Dupont, P. S., High School | Wilmington | `2f93cf4e-ac4e-4d9b-abdd-b37ab1cf3f1f` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4/4/4/3.5 = 3.8'}] |
| [86003080](86003080/README.md) | Stinson, J., Farm | Newark | `0cffb920-646d-4f43-8ae5-a46da94f17e9` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3/3/3.5/3.5 = 3.3'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.5'}] |
| [86003082](86003082/README.md) | Walker, R., Barn | Newark | `92beef45-b6c6-46e7-a377-28d4c5b0b2ef` | held | HELD | [{'label': 'Final', 'scores': '3/2.5/3.5/4/2.5 = 3.1'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/4/2.5 = 3.3'}] |
| [86003084](86003084/README.md) | Bartley--Tweed Farm | Newark | `189da21b-462f-4d6b-ba07-3d989e94af41` | held | HELD | [{'label': 'Final', 'scores': '3/3.5/4/3.5/2.5 = 3.3'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/4/3/3 = 3.4'}] |
| [86003085](86003085/README.md) | Dixon, S. P., Farm | Newark | `0c943e2e-b72e-4061-8ac0-25bb477dda15` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/2.5/3.5 = 3.3'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.5'}] |
| [86003087](86003087/README.md) | Eastburn, Davis, Farm | Newark | `230fadde-941a-4856-9331-963d6676f9ed` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4.0/3.5/4.0/3.5 = 3.7'}] |
| [86003088](86003088/README.md) | Eastburn, J., Barn | Newark | `ca1dec36-b962-44ac-9065-e1135c1450c1` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.0/3.5/3.0 = 3.3'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.0/3.5/3.5 = 3.4'}] |
| [86003089](86003089/README.md) | Lindsay, J., Barn | Newark | `4be771f1-57d0-4620-8e5a-30489f4a5a4a` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/3.5/4.0/4.5 = 4.0'}] |
| [86003091](86003091/README.md) | Mason, J., Farm | Newark | `dde10607-00b7-4bb1-a1e3-aa536d465af8` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.0/3.0/4.0/4.0 = 3.4'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.0/4.0/4.0 = 3.6'}] |
| [86003093](86003093/README.md) | McCormack, J., Farm | Newark | `a178b063-cb57-47e3-b0ff-57e8a1ca3966` | held | HELD | [{'label': 'Final', 'scores': '3.5/2.5/3.0/3.0/3.5 = 3.1'}, {'label': 'Re-Judge', 'scores': '3.5/3.0/3.5/3.5/3.5 = 3.4'}] |
| [86003094](86003094/README.md) | J. McDaniel Farm | Newark | `23629db8-4191-4d35-95be-5190eee93c79` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.0 = 3.4'}, {'label': 'Re-Judge', 'scores': '4.0/3.5/3.5/4.0/3.0 = 3.6'}] |
| [86003101](86003101/README.md) | T. Pierson Farm | Newark | `7d5de929-d02c-44aa-af31-72a862039238` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.0/2.5/3.0 = 3.1'}, {'label': 'Re-Judge', 'scores': '3.5/3.0/3.5/3.5/3.0 = 3.3'}] |
| [86003755](86003755/README.md) | F. W. Woolworth Company Building | Wilmington | `04070e25-f3ff-4cc3-99fe-520189bbe941` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/3.5/2.5/4.5 = 3.7'}, {'label': 'Re-Judge', 'scores': '4.0/4.0/3.5/3.5/4.5 = 3.9'}] |
| [87001517](87001517/README.md) | Cornucopia | Middletown | `6d2285f0-d7eb-4ee3-9723-1ce7c8f83a48` | finished | PASS | [{'label': 'Final', 'scores': '3.0/4.0/3.5/3.5/3.5 = 3.5'}] |
| [88003132](88003132/README.md) | Chambers House | Newark | `3c5d37ea-8235-4f54-84f5-f2fb9cf01a10` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.5/3.5/3.5/3.5 = 3.4'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.5'}] |
| [89000007](89000007/README.md) | John C. Vansant House | Newark | `2fe84c1a-dc3c-4a65-9887-7770829c9218` | finished | PASS | [{'label': 'Final', 'scores': '4.0/3.0/3.5/3.0/4.0 = 3.5'}] |
| [90001072](90001072/README.md) | White Hall | Bear | `027e1e1f-d460-48b7-9ca0-02aca7b71961` | finished | PASS | [{'label': 'Final', 'scores': '3.0/4.0/3.5/4.5/3.5 = 3.7'}] |
| [90001714](90001714/README.md) | Hersey--Duncan House | Wilmington | `3cc332bb-8946-4871-a307-fd00543774a4` | finished | PASS | [{'label': 'Final', 'scores': '3.0/4.0/3.0/3.5/2.5 = 3.2'}, {'label': 'Re-Judge', 'scores': '3.5/4.0/3.5/4.0/3.0 = 3.6'}] |
| [90001715](90001715/README.md) | Naaman's Creek School | Claymont | `fabe2192-4c9a-49b7-a7be-ce3349decd32` | finished | PASS | [{'label': 'Final', 'scores': '3.0/4.5/3.0/4.0/4.0 = 3.7'}] |
| [92001131](92001131/README.md) | Windsor | Port Penn | `183e33aa-a4a3-4372-b6be-ec902ded187b` | held | HELD | [{'label': 'Final', 'scores': '2.5/3.5/3.0/4.0/2.5 = 3.1'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4.0/2.5 = 3.4'}] |
| [92001132](92001132/README.md) | Green Meadow | Odessa | `92ae04f0-ebb8-4d58-ae44-c20bb0225100` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/3.5/3.5/3.0 = 3.6'}] |
| [92001133](92001133/README.md) | Johnson Home Farm | Taylor's Bridge | `7af8a106-a659-48e5-a293-eb500069796c` | held | HELD | [{'label': 'Final', 'scores': '3.5/4.5/3.5/4.0/2.5 = 3.6'}, {'label': 'Re-Judge', 'scores': '3.5/4.0/3.5/4.0/2.5 = 3.5'}] |
| [92001134](92001134/README.md) | Mount Pleasant | Smyrna | `606e3d80-0b50-410c-aa5a-bc8b70ad90f4` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4.0/3.5/4.0/3.0 = 3.6'}] |
| [92001135](92001135/README.md) | Savin--Wilson House | Smyrna | `762f998e-9ed0-43bf-a8ba-948f0c53aee9` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.5/3.0/3.5/2.5 = 3.1'}, {'label': 'Re-Judge', 'scores': '4.0/4.0/3.5/3.5/3.0 = 3.6'}] |
| [92001136](92001136/README.md) | Thomas, David W., House | Odessa | `b15cb091-be19-4744-9e05-d8cf38c99da9` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4.0/3.5/4.0/3.0 = 3.6'}] |
| [92001137](92001137/README.md) | Brook Ramble | Townsend | `96dc9244-e66d-4131-ad4f-152e29d4703c` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/4.0/3.5/3.0 = 3.5'}] |
| [92001139](92001139/README.md) | Hill Island Farm | Odessa | `c8bcd93d-69dd-43b1-8c95-156a25a5b9af` | finished | PASS | [{'label': 'Final', 'scores': '2.5/3.0/3.5/3.5/2.0 = 2.9'}, {'label': 'Re-Judge', 'scores': '4.0/3.5/4.0/4.0/3.0 = 3.7'}] |
| [92001142](92001142/README.md) | Springer, Charles, Tavern | Wilmington | `1d26370c-3a55-4e8c-a89d-ace9e6fcf295` | finished | PASS | [{'label': 'Final', 'scores': '4.0/3.5/4.0/3.5/3.5 = 3.7'}] |
| [92001143](92001143/README.md) | Archmere | Claymont | `4fb9dbe7-f9b4-40bb-83f5-bb98b59d304d` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.0/4.0/3.5 = 3.40'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4.0/3.5 = 3.60'}] |
| [92001144](92001144/README.md) | Cloud, Abner, House | Wilmington | `ba389a63-0802-405d-acc5-e067ac545882` | finished | PASS | [{'label': 'Final', 'scores': '4.0/3.5/3.5/3.5/4.0 = 3.70'}] |
| [93000628](93000628/README.md) | Armstrong Lodge No. 26, A. F. & A. M. | Newport | `c53e067f-caa6-47be-bd0d-e043d84920f1` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/4.0/4.0 = 3.70'}] |
| [93000629](93000629/README.md) | Woman's Club of Newport | Newport | `b9dcde62-5c5e-46e7-93ac-bfccaa58e71b` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4.0/3.5/3.5/4.0 = 3.70'}] |
| [93000631](93000631/README.md) | Tatnall, Joseph, House | Newport | `f093898d-4fff-49ed-9182-947ae3bcca42` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/3.5/3.0/4.0 = 3.70'}] |
| [93000633](93000633/README.md) | Galloway--Walker House | Newport | `7ef14e05-5cf8-4ecd-9e20-59cb397ec5d3` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.5/3.5/3.5/2.5 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [93000634](93000634/README.md) | Newport National Bank | Newport | `ed32dc58-3a19-46fd-8e11-caba8d385692` | finished | PASS | [{'label': 'Final', 'scores': '4.5/4.0/4.0/4.0/4.5 = 4.20'}] |
| [93000635](93000635/README.md) | Collison House | Newport | `293c812d-0074-40f2-9946-459036d9e053` | finished | PASS | [{'label': 'Final', 'scores': '4.0/3.5/3.5/4.0/3.5 = 3.7'}] |
| [93000887](93000887/README.md) | Pyle, Joshua, House and Wagon Barn | Wilmington | `b833c566-cab3-496c-9659-4e9f6fca1d73` | held | HELD | [{'label': 'Final', 'scores': '2.5/3.0/2.5/3.5/2.0 = 2.7'}, {'label': 'Re-Judge', 'scores': '3.0/4.0/3.0/3.5/2.5 = 3.2'}] |
| [93000888](93000888/README.md) | Meeteer House | Newark | `798c58c3-d153-4617-8af8-33c9612d9ef7` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/2.5/3.5/4.0 = 3.6'}, {'label': 'Re-Judge', 'scores': '4.0/4.0/4.0/3.5/4.0 = 3.9'}] |
| [93000989](93000989/README.md) | Justis, Thomas, House | Wilmington | `ae38028d-a3a9-4ee8-8010-23f6c1fb1367` | finished | PASS | [{'label': 'Final', 'scores': '4.0/3.5/3.5/4.0/4.0 = 3.8'}] |
| [94001014](94001014/README.md) | Walnut Green School | Greenville | `2fc9ffcf-8908-40ea-9bfa-bc362a86d518` | finished | PASS | [{'label': 'Final', 'scores': '4.0/3.5/3.5/4.0/4.5 = 3.9'}] |
| [94001078](94001078/README.md) | Hickman Blacksmith Shop and House | Marshallton | `849e0ab3-3122-4cce-a9f3-21553b26177e` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4.0/3.5/4.5/3.0 = 3.7'}] |
| [94001177](94001177/README.md) | Springer--Cranston House | Marshalltown | `1d92fc0c-9f8e-471f-8d0a-88591459f170` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4.0/4.0/3.5/3.5 = 3.7'}] |
| [95000093](95000093/README.md) | Merestone | Newark | `2df38b70-1b5c-44c8-a17b-067aec413f1b` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4.0/3.5/3.5/4.0 = 3.7'}] |
| [97001120](97001120/README.md) | Penn Farm of the Trustees of the New Castle Common | New Castle | `23f6a77e-ebbc-49f7-beed-40ad4cf2ea32` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/4.0/3.5/3.0 = 3.7'}] |

## Census refs without a sculpt script yet

- 01000885 Cloud--Reese House — status unmatched, held: no defensible footprint: nearest candidate 209.8m score 25.0
- 01001006 Grose, Robert, House — status unmatched, held: no defensible footprint: nearest candidate 286.4m score 0.0
- 02000035 Wilmington YMCA — status unmatched, held: no defensible footprint: nearest candidate 193.3m score 19.7
- 03000172 Mount Cuba — status unmatched, held: no defensible footprint: nearest candidate 183.0m score 25.0
- 03001385 St. Joseph's Catholic Church — status unmatched, held: no defensible footprint: nearest candidate 19.7m score 20.3
- 06000283 Liedlich, Charles and Edith, House — status unmatched, held: no defensible footprint: nearest candidate 148.9m score 0.0
- 06000284 Hickman Row — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 06000313 Bellevue Range Rear Light Station — status unmatched, held: structure: tier S, never forced into a building footprint
- 07000792 Cool Spring Park Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 08001204 West 9th Street Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 09000050 Carney, John, Agricultural Complex — status unmatched, held: no defensible footprint: nearest candidate 202.3m score 21.1
- 09000051 Rosemont — status unmatched, held: no defensible footprint: nearest candidate 215.9m score 25.0
- 100000656 House at 901 Mt. Lebanon Rd. — status unmatched, held: no defensible footprint: nearest candidate 37.4m score 2.6
- 100000729 Cox--Phillips--Mitchell Agricultural Complex — status unmatched, held: site: tier S, never forced into a building footprint
- 100004954 Parker's Dairy Palace — status finished, held: —
- 100004955 Newark Union Church and Cemetery — status unmatched, held: no defensible footprint: nearest candidate 291.8m score 0.0
- 100005688 American Vulcanized Fibre Company-Wilmington Plant — status unmatched, held: no defensible footprint: nearest candidate 26.4m score 13.6
- 10000597 Owl's Nest Country Place — status unmatched, held: no defensible footprint: nearest candidate 109.2m score 30.0
- 100011906 Independence Mall — status unmatched, held: no defensible footprint: nearest candidate 39.0m score 1.0
- 11000036 Johnson--Morris House — status unmatched, held: no defensible footprint: nearest candidate 234.8m score 25.0
- 11000522 Rodney Square Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 12000165 Stockton--Montmorency — status unmatched, held: no defensible footprint: nearest candidate 39.2m score 30.8
- 12000378 Riverview Cemetery Company of Wilmington, Delaware — status unmatched, held: site: tier S, never forced into a building footprint
- 66000259 Eleutherian Mills — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000260 Fort Christina — status unmatched, held: site: tier S, never forced into a building footprint
- 67000003 New Castle Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 70000171 Dingee, Jacob, House — status unmatched, held: no defensible footprint: nearest candidate 16.9m score 23.1
- 70000172 Dingee, Obadiah, House — status unmatched, held: no defensible footprint: nearest candidate 15.1m score 24.9
- 70000173 Ferris, Zachariah, House — status unmatched, held: no-model: house moved 1976 to Willingtown Square (500 block N. Market St., Wilmington); top candidate at original 414 W. 2nd St. point is Wilmington Fire Department Station 1 (wrong building); no candidate at moved site in Overture 2026-12-16.0 match set — rematch at Willingtown Square in future release, then sculpt
- 71000224 Center Meeting and Schoolhouse — status unmatched, held: no defensible footprint: nearest candidate 146.4m score 13.5
- 71000227 Odessa Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 71000229 Brandywine Village Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 71000230 Breck's Mill Area — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 71000231 Louviers — status unmatched, held: no defensible footprint: nearest candidate 181.7m score 18.2
- 71000233 Winterthur Museum and Gardens — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 72000284 Middletown Academy — status unmatched, held: no defensible footprint: nearest candidate 10.9m score 29.1
- 72000288 Appoquinimink Friends Meetinghouse — status unmatched, held: no defensible footprint: nearest candidate 113.8m score 25.0
- 72000289 Rockland Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 72000291 Brandywine Manufacturers Sunday School — status unmatched, held: no defensible footprint: nearest candidate 74.7m score 25.0
- 72000293 Lower Louviers and Chicken Alley — status unmatched, held: no defensible footprint: nearest candidate 92.1m score 45.2
- 72000295 Old First Presbyterian Church of Wilmington — status unmatched, held: no defensible footprint: nearest candidate 33.1m score 27.1
- 73000506 Ashland Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 73000507 Old Union Methodist Church — status unmatched, held: no defensible footprint: nearest candidate 42.8m score 25.0
- 73000509 Coffee Run Mission Site — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 73000510 Hockessin Friends Meetinghouse — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 73000511 Lum's Mill House — status unmatched, held: no defensible footprint: nearest candidate 7.7m score 32.3
- 73000512 McCoy House — status unmatched, held: no defensible footprint: nearest candidate 46.8m score 25.0
- 73000515 Greenlawn — status unmatched, held: no defensible footprint: nearest candidate 289.8m score 0.0
- 73000516 Hedgelawn — status unmatched, held: no-model: demolished — Hedgelawn burned in controlled demolition 30 April 2017 for motorcycle retail development; named Overture footprint (1658m2) is the replacement retail building, not the NRHP house; no other defensible candidate
- 73000518 Noxontown — status unmatched, held: site: tier S, never forced into a building footprint
- 73000519 Old St. Anne's Church — status unmatched, held: no defensible footprint: nearest candidate 46.9m score 25.0
- 73000520 Strand Millas and Rock Spring — status unmatched, held: no defensible footprint: nearest candidate 59.7m score 45.5
- 73000522 Hermitage, The — status unmatched, held: no defensible footprint: nearest candidate 299.3m score 0.0
- 73000525 Fisher, Andrew, House — status unmatched, held: no defensible footprint: nearest candidate 244.3m score 0.0
- 73000526 Old College Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 73000528 Cooch's Bridge Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 73000531 White Clay Creek Presbyterian Church — status unmatched, held: no defensible footprint: nearest candidate 78.3m score 25.0
- 73000532 Red Clay Creek Presbyterian Church — status unmatched, held: no defensible footprint: nearest candidate 14.8m score 25.2
- 73000533 Old Drawyers Church — status unmatched, held: no defensible footprint: nearest candidate 65.7m score 18.6
- 73000535 Shallcross, Sereck, House — status unmatched, held: no defensible footprint: nearest candidate 60.4m score 17.4
- 73000541 Old Brick Store — status unmatched, held: no defensible footprint: nearest candidate 118.6m score 25.0
- 73000543 St. James Church — status unmatched, held: no defensible footprint: nearest candidate 6.9m score 33.1
- 73000544 Hart House — status unmatched, held: no defensible footprint: nearest candidate 76.4m score 0.0
- 73000546 Liston House — status unmatched, held: no defensible footprint: nearest candidate 90.6m score 0.0
- 73000547 Continental Army Encampment Site — status unmatched, held: site: tier S, never forced into a building footprint
- 73000548 Lobdell Estate, Minquadale Home — status unmatched, held: no-model: demolished between 1984 and 2002 (Lobdell Estate/Minquadale Home); candidates are modern replacement complex, no defensible footprint
- 73000549 McLane, Louis, House — status unmatched, held: no-model: demolished 2014 (Louis McLane House, 606 Market St.); top candidate is replacement/merged commercial building, not the narrow three-bay house; no defensible footprint
- 73000550 Village of Arden — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 73000552 Wooddale Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 74000600 Christiana Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 75000543 Eastern Lock of the Chesapeake and Delaware Canal — status unmatched, held: structure: tier S, never forced into a building footprint
- 76000572 St. Joseph's on the Brandywine — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 76000574 Brandywine Park — status unmatched, held: site: tier S, never forced into a building footprint
- 76000576 Delaware Avenue Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 76000578 Old Asbury Methodist Church — status unmatched, held: no defensible footprint: nearest candidate 36.6m score 26.4
- 76002290 New Castle and Frenchtown Railroad Right-of-Way — status unmatched, held: site: tier S, never forced into a building footprint
- 76002296 Brandywine Village Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 77000387 Swanwyck — status unmatched, held: no-model: NRHP point erroneous/superseded — Swanwyck now 132 Linstone Ave. ~314m SE of point; candidate set contains only subdivision houses near point, no footprint at correct location in match set — rematch at Linstone Ave. in future release, then sculpt
- 77000388 Aiken's Tavern Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 77000389 Eastburn--Jeanes Lime Kilns Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78000896 Middletown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78000897 Reading, Philip, Tannery — status unmatched, held: no defensible footprint: nearest candidate 297.8m score 0.0
- 78000899 St. Joseph's Church — status unmatched, held: no defensible footprint: nearest candidate 12.0m score 28.0
- 78000900 Montchanin Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78000902 MacDonough, Comdr. Thomas, House — status unmatched, held: no defensible footprint: nearest candidate 20.9m score 32.0
- 78000903 Ashton Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78000905 Liston Ranger Rear Light Station — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78000906 Nelson, John B., House — status unmatched, held: no defensible footprint: nearest candidate 250.0m score 0.0
- 78000907 Port Penn Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78000912 Rockford Park — status unmatched, held: site: tier S, never forced into a building footprint
- 79000625 Public School No. 111-C — status unmatched, held: no defensible footprint: nearest candidate 23.5m score 16.5
- 79000626 Achmester — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79000627 Mount Cuba Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79000628 Ferguson, Robert, House — status unmatched, held: no defensible footprint: nearest candidate 243.9m score 0.0
- 79000629 Walnut Lane — status unmatched, held: no-model: demolished before 1992 (Walnut Lane, 4133 Ogletown Rd); candidates are successor commercial/medical buildings, no defensible footprint
- 79000630 Wooddale Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79000631 Baynard Boulevard Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79000632 Brown, Dr. John A., House — status unmatched, held: no defensible footprint: nearest candidate 251.0m score 0.0
- 79000635 Quaker Hill Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79000637 STATE OF PENNSYLVANIA (steamboat) — status unmatched, held: structure: tier S, never forced into a building footprint
- 79000640 Graves Mill Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80000932 Wilmington and Western Railroad — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80000936 Lower Market Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80000937 Philips-Thompson Buildings — status unmatched, held: no-model: demolished — Philips-Thompson Buildings replaced by One Christina Center (top candidate 30d06f76, 3161.5m2, 18 floors, point-in-footprint); no defensible surviving footprint
- 80000939 Auburn Mills Historic  District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80004486 Garrett Snuff Mills Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 81000192 Brandywine Park and Kentmere Parkway (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82002325 Chelsea — status unmatched, held: no defensible footprint: nearest candidate 40.8m score 25.0
- 82002327 Correll's Farm and Lawn Supply — status unmatched, held: no defensible footprint: nearest candidate 11.9m score 28.1
- 82002332 Hanson, B. F., House — status unmatched, held: no defensible footprint: nearest candidate 38.6m score 20.1
- 82002333 New Castle Ice Piers — status unmatched, held: structure: tier S, never forced into a building footprint
- 82002335 Aetna Hose, Hook and Ladder Company Fire Station No. 2 — status held, held: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues
- 82002336 Baily House — status unmatched, held: no defensible footprint: nearest candidate 287.6m score 0.0
- 82002337 Building at 140 W. Main Street — status unmatched, held: no defensible footprint: nearest candidate 7.7m score 32.3
- 82002338 Building at 28--34 1/2 Academy Street — status unmatched, held: no-model: demolished/replaced — 2.5-story 16-bay frame row house at 28-34.5 Academy St. Newark replaced by Hyatt Place Newark/Main Street hotel (top candidate c21e0959, 903m2, point-in-footprint, is the modern hotel); no candidate matches historic building; Bernardon project description: other site structures demolished, Green Mansion partially retained
- 82002347 Old First Presbyterian Church — status unmatched, held: no defensible footprint: nearest candidate 13.6m score 26.4
- 82002350 St. Thomas Episcopal Church — status unmatched, held: no defensible footprint: nearest candidate 6.9m score 33.1
- 82002352 Wright House — status unmatched, held: no defensible footprint: nearest candidate 163.0m score 25.0
- 82002358 Starl House — status unmatched, held: no defensible footprint: nearest candidate 145.2m score 0.0
- 83001334 Eighth Street Park Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83001335 Fell Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83001336 New Century Club — status unmatched, held: no defensible footprint: nearest candidate 11.0m score 29.0
- 83001338 Centreville Historic District — status unmatched, held: no defensible footprint: nearest candidate 101.6m score 45.0
- 83001342 Kerr, Andrew, House — status unmatched, held: no defensible footprint: nearest candidate 7.1m score 32.9
- 83001345 Bank of Newark Building — status unmatched, held: no defensible footprint: nearest candidate 285.5m score 0.0
- 83001387 Building at 34 Choate Street — status unmatched, held: no defensible footprint: nearest candidate 285.4m score 0.0
- 83001394 Granite Mansion — status unmatched, held: no defensible footprint: nearest candidate 296.5m score 0.0
- 83001400 Mt. Airy School No. 27 — status unmatched, held: site: tier S, never forced into a building footprint
- 83001405 State Theater — status unmatched, held: no defensible footprint: nearest candidate 16.3m score 23.7
- 83001408 Wilson, Edward R., House — status unmatched, held: no defensible footprint: nearest candidate 18.0m score 22.0
- 83003513 Cool Spring Park Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83003515 Delaware City Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84000312 New Castle Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84000439 Bancroft and Sons Cotton Mills — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84000819 Brandywine Powder Mills District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84000835 Fairview — status unmatched, held: no defensible footprint: nearest candidate 249.7m score 0.0
- 84000841 Eighth Street Park Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84000846 Odessa Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84000850 Pharo House — status unmatched, held: no defensible footprint: nearest candidate 121.2m score 25.0
- 84000854 Shipley Run Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85000151 Gray, Charles, Printing Shop — status unmatched, held: no defensible footprint: nearest candidate 9.1m score 30.9
- 85000154 Old Town Hall Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85000314 Lower Market Street Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85002103 Armstrong-Walker House — status unmatched, held: no defensible footprint: nearest candidate 7.4m score 32.6
- 85002104 Belleview — status unmatched, held: no defensible footprint: nearest candidate 6.5m score 33.5
- 85002105 Holton, S., Farm — status unmatched, held: no defensible footprint: nearest candidate 218.0m score 21.2
- 85002106 Maple Grove Farm — status unmatched, held: no defensible footprint: nearest candidate 297.7m score 0.0
- 85002108 Choptank — status unmatched, held: no defensible footprint: nearest candidate 227.0m score 25.0
- 85002109 Fields Heirs — status unmatched, held: no-model: demolished between 1992 and 2002 (Fields Heirs; scheduled demolition for commercial development in 1993 DelDOT study); top candidate is modern commercial footprint, no defensible footprint
- 85002110 Eliason, A., House — status unmatched, held: no defensible footprint: nearest candidate 274.4m score 21.7
- 85002112 Old Ford Dairy — status unmatched, held: no defensible footprint: nearest candidate 275.1m score 0.0
- 85002113 Retirement Farm — status unmatched, held: no defensible footprint: nearest candidate 215.4m score 21.4
- 85002114 Vandegrift, J., House — status unmatched, held: no defensible footprint: nearest candidate 215.5m score 0.0
- 85002115 Williams, J. K., House — status unmatched, held: no defensible footprint: nearest candidate 255.0m score 0.0
- 85002116 Cleaver House — status unmatched, held: no defensible footprint: nearest candidate 197.9m score 23.2
- 85002118 Idalia Manor — status unmatched, held: no defensible footprint: nearest candidate 230.9m score 25.0
- 85002119 Woodside — status unmatched, held: no defensible footprint: nearest candidate 207.9m score 25.0
- 85002120 Elm Grange — status unmatched, held: no defensible footprint: nearest candidate 294.5m score 0.0
- 85002121 Gordon, J. M., House — status unmatched, held: no defensible footprint: nearest candidate 169.3m score 18.8
- 85002122 Higgins, S., Farm — status unmatched, held: no defensible footprint: nearest candidate 213.1m score 0.0
- 85002123 McWhorter House — status unmatched, held: no defensible footprint: nearest candidate 278.9m score 0.0
- 85003220 East Brandywine Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85003221 Quaker Hill Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85003523 Fairview — status unmatched, held: no defensible footprint: nearest candidate 61.3m score 25.0
- 85003524 Mondamon Farm — status unmatched, held: no defensible footprint: nearest candidate 26.8m score 43.2
- 85003526 Weston — status unmatched, held: no defensible footprint: nearest candidate 316.7m score 30.0
- 85003528 Choptank-Upon-The-Hill — status unmatched, held: no defensible footprint: nearest candidate 285.9m score 0.0
- 86000008 Wawaset Park Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86001029 Townsend Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86001555 Ott's Chapel — status unmatched, held: no defensible footprint: nearest candidate 8.5m score 31.5
- 86002945 Marshallton United Methodist Church — status unmatched, held: no defensible footprint: nearest candidate 6.3m score 33.7
- 86003081 Walker, J., Farm — status unmatched, held: no defensible footprint: nearest candidate 215.3m score 0.0
- 86003083 Armstrong, A., Farm — status unmatched, held: no defensible footprint: nearest candidate 284.8m score 0.0
- 86003098 McIntyre, J., Farm — status unmatched, held: no defensible footprint: nearest candidate 119.7m score 30.0
- 86003099 Morgan, William, Farm — status unmatched, held: no defensible footprint: nearest candidate 23.6m score 16.4
- 86003103 Springer Farm — status unmatched, held: no defensible footprint: nearest candidate 110.1m score 30.0
- 86003486 Old Ford Dairy (Boundary Increase) — status unmatched, held: no defensible footprint: nearest candidate 255.3m score 0.0
- 87000034 Delaware Avenue Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87000663 Breck's Mill Area--Henry Clay Village Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87000683 Breck's Mill Area--Henry Clay Village Historic District (Boundary Decrease) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87000944 Church Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87001494 Fairview — status unmatched, held: no defensible footprint: nearest candidate 132.3m score 30.0
- 87001508 Biggs, Gov. Benjamin T., Farm — status unmatched, held: no defensible footprint: nearest candidate 6.3m score 33.7
- 87002434 Poplar Hall — status unmatched, held: no defensible footprint: nearest candidate 34.8m score 35.2
- 88001160 Montgomery House — status unmatched, held: no defensible footprint: nearest candidate 12.4m score 27.6
- 89000008 Kingswood Methodist Episcopal Church — status unmatched, held: no defensible footprint: nearest candidate 6.6m score 33.4
- 89000287 Marcus Hook Range Rear Light — status unmatched, held: no defensible footprint: nearest candidate 22.6m score 17.4
- 89000288 Reedy Island Range Rear Light — status unmatched, held: structure: tier S, never forced into a building footprint
- 92001130 Vandyke--Heath House — status unmatched, held: no defensible footprint: nearest candidate 249.2m score 0.0
- 92001141 Armor, James, House — status unmatched, held: no defensible footprint: nearest candidate 9.6m score 30.4
- 93000627 Killgore, Joseph, House — status unmatched, held: no defensible footprint: nearest candidate 217.1m score 12.9
- 93000630 Killgore Hall — status unmatched, held: no defensible footprint: nearest candidate 22.8m score 17.2
- 93000632 Weldin, Lewis, House — status unmatched, held: no defensible footprint: nearest candidate 14.4m score 25.6
- 93001515 Galloway--Walker House — status finished, held: —
- 95001032 Iron Hill School No. 112C — status unmatched, held: no defensible footprint: nearest candidate 132.5m score 14.6
- 95001033 North Saint Georges Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 95001145 Johnson, William Julius "Judy" House — status unmatched, held: no defensible footprint: nearest candidate 15.3m score 24.7
- 97000790 Cooch's Bridge Historic District (Boundary Decrease) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97000835 Graham, Robert, House — status unmatched, held: no defensible footprint: nearest candidate 16.7m score 23.3
- 97000836 Mayfield — status unmatched, held: no defensible footprint: nearest candidate 200.1m score 25.0
- 98001095 Torbert Street Livery Stables — status unmatched, held: no defensible footprint: nearest candidate 241.8m score 25.0
- 98001096 Justis--Jones House — status unmatched, held: no defensible footprint: nearest candidate 10.6m score 29.4
- 98001097 Mount Pleasant Methodist Episcopal Church and Parsonage — status unmatched, held: no defensible footprint: nearest candidate 236.1m score 15.2
- 98001098 Gibraltar — status unmatched, held: no defensible footprint: nearest candidate 6.8m score 33.2
- 99001275 Fort Dupont Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 99001276 Wilmington Rail Viaduct — status unmatched, held: structure: tier S, never forced into a building footprint
