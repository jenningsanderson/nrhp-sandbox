# Ada County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-ada-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 166 · sculpt scripts: 116 · packages built: 116 · package failures: 0 · census refs without sculpt: 50
- Index counts: `{"entries": 166, "finished": 41, "held": 75, "queued": 0, "unmatched": 50, "publishableRefs": 41}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03000064](03000064/README.md) | Anduiza Hotel | Boise | `14608468-1ce4-4f43-b8c6-399fad54840d` | finished | PASS | [{'label': 'Final', 'scores': '3/4/4/4/3 = 3.60'}] |
| [05000344](05000344/README.md) | Star Camp | Star | `64ff12f1-2ec9-4691-ba0c-18dadae85e12` | finished | PASS | 4.4 |
| [05001599](05001599/README.md) | Bell, R.H. and Jessie, House | Meridian | `72dfd539-313e-47de-a8b2-01af11b6421e` | finished | PASS | 3.8 |
| [05001600](05001600/README.md) | Hill, Clara, House | Meridian | `4e2c9ed1-7d5b-4507-92b0-fa5603028318` | held | HELD | [{'label': 'Final', 'scores': '4/4/4/3/2 = 3.40'}] |
| [06000709](06000709/README.md) | 06000709 | — | `—` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [06000710](06000710/README.md) | 06000710 | — | `—` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
| [08000905](08000905/README.md) | 08000905 | — | `—` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/2 = 3.00'}] |
| [100004402](100004402/README.md) | 100004402 | — | `—` | finished | PASS | 3.8 |
| [100004672](100004672/README.md) | 100004672 | — | `—` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/2 = 2.60'}] |
| [100005362](100005362/README.md) | 100005362 | — | `—` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/3/4 = 3.40'}, {'label': 'Final', 'scores': '4/3/4/4/4 = 3.80'}] |
| [10000546](10000546/README.md) | 10000546 | — | `—` | finished | PASS | 3.6 |
| [100008287](100008287/README.md) | 100008287 | — | `—` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/3/2 = 2.60'}] |
| [100011242](100011242/README.md) | 100011242 | — | `—` | held | HELD | [{'label': 'Final', 'scores': '4/4/3/3/2 = 3.20'}] |
| [11000777](11000777/README.md) | 11000777 | — | `—` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/2 = 3.00'}] |
| [66000305](66000305/README.md) | 66000305 | — | `—` | finished | PASS | 3.6 |
| [71000289](71000289/README.md) | 71000289 | — | `—` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2/2 = 2.60'}] |
| [72000431](72000431/README.md) | 72000431 | — | `—` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/4 = 3.60'}] |
| [72000434](72000434/README.md) | 72000434 | — | `—` | finished | PASS | 3.6 |
| [74000724](74000724/README.md) | 74000724 | — | `—` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}] |
| [74000725](74000725/README.md) | 74000725 | — | `—` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [74000726](74000726/README.md) | Christ Chapel | Boise | `ad4d8790-ea5b-4a21-9dd2-25ff48c515e0` | finished | PASS | 3.6 |
| [74000727](74000727/README.md) | GAR Hall | Boise | `8b13888f-43c7-4191-a8f4-d18f8bcdd52c` | held | HELD | 3.0 |
| [74000728](74000728/README.md) | Idanha Hotel | Boise | `d4d9e6ea-1144-4509-8f7d-a13b1dd427f4` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/4 = 3.4'}] |
| [74000730](74000730/README.md) | Union Pacific Mainline Depot | Boise | `f09b45f7-de0f-4976-875e-ad4eedf01870` | held | HELD | 3.0 |
| [76000664](76000664/README.md) | Immanuel Evangelical Lutheran Church | Boise | `c9423f09-cbd5-4aa4-b805-d3e21db082de` | held | HELD | 3.0 |
| [77000449](77000449/README.md) | Moore-Cunningham House | Boise | `b374cc65-c6c5-404d-8979-48a2f00a2eee` | held | HELD | 3.0 |
| [78001029](78001029/README.md) | Alexanders | Boise | `b3a30b72-71ba-4502-803e-43065d1d35b0` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/4/4 = 3.6'}] |
| [78001030](78001030/README.md) | Boise City National Bank | Boise | `214a4d4c-72a5-4d83-baac-d4459a3b5106` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/3/4 = 3.6'}] |
| [78001031](78001031/README.md) | Christian Church | Boise | `ce94b237-6545-4111-8090-48a0000a09a0` | held | HELD | 2.6 |
| [78001032](78001032/README.md) | Elks Temple | Boise | `6139987c-80d8-48c6-a4ff-72a234bb9c06` | held | HELD | 3.0 |
| [78001033](78001033/README.md) | Idaho Building | Boise | `09711805-d814-4854-8345-31b78a53acd0` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/4 = 3.4'}] |
| [78001035](78001035/README.md) | St. John's Cathedral | Boise | `8f21b3b3-d99f-429e-bf06-4896c6af46fa` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/4 = 3.4'}] |
| [79000763](79000763/README.md) | Artesian Water Co. Pumphouse and Wells | Boise | `806ffc76-e028-4d42-ad0d-3ea23b3f473a` | held | HELD | 2.6 |
| [79000764](79000764/README.md) | Hopffgarten House | Boise | `ffe80014-313c-4978-b001-58b686824856` | finished | PASS | 3.6 |
| [79000765](79000765/README.md) | McCarthy, Judge Charles P., House | Boise | `3cd61c07-03b5-4eaf-b2fa-c0a2e9f60af2` | held | HELD | 3.0 |
| [79000767](79000767/README.md) | Union Block and Montandon Buildings | Boise | `63236fec-45ab-4b25-9e47-515b4915acdb` | held | HELD | 3.0 |
| [79000768](79000768/README.md) | Bown, Joseph, House | Boise | `d3628883-6e05-48fc-bb83-6e954bee6c53` | finished | PASS | 3.6 |
| [80001288](80001288/README.md) | Eagle Adventist Schoolhouse | Eagle | `dac86967-bfbd-4956-97fb-a6e3f0e12c41` | held | HELD | 3.2 |
| [80001289](80001289/README.md) | Short, O. F., House | Eagle | `c0bcc7a9-6b68-41ce-9d28-6ee29233b88d` | held | HELD | 2.8 |
| [80001291](80001291/README.md) | Tuttle, Bishop Daniel S., House | Boise | `90434a9a-a59a-41df-9c2d-c48a74b95979` | held | HELD | 2.8 |
| [82000175](82000175/README.md) | Abbs, Walter, House | Boise | `baa961e3-bc57-40bb-ab10-6aab55681684` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/3/4 = 3.6'}] |
| [82000177](82000177/README.md) | Aiken's Hotel | Eagle | `19128e81-7139-4368-b492-6996af528cc0` | finished | PASS | 3.8 |
| [82000180](82000180/README.md) | Boise High School Campus | Boise | `c9423f09-cbd5-4aa4-b805-d3e21db082de` | held | PASS | [{'label': 'Final', 'scores': '4/3/3/4/4 = 3.60'}] |
| [82000181](82000181/README.md) | Boise Junior College Administration Building | Boise | `75d2634c-c68d-4767-b2af-19a4d7482462` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/4 = 3.60'}] |
| [82000182](82000182/README.md) | Brunzell House | Boise | `67f5e83e-91e6-4b1e-ae22-5a4051ce701e` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [82000185](82000185/README.md) | C. C. Cavanah House | Boise | `da6210bb-0860-4182-b8fd-7e6fdd512bdb` | finished | PASS | 3.6 |
| [82000186](82000186/README.md) | Boise Junior High School | Boise | `a41819a3-c754-49e3-865f-fa07ef1d707c` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/4/2 = 3.20'}] |
| [82000187](82000187/README.md) | Chinese Odd Fellows Building | Boise | `fb48189d-3c54-457d-bede-2ad0f5fd2cfa` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/4/2 = 3.20'}] |
| [82000188](82000188/README.md) | Henry Coffin House | Boise | `cede1874-88d8-4c51-b086-da1e4dc77f16` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/2 = 3.00'}] |
| [82000190](82000190/README.md) | Collister School | Boise | `23daac45-3682-4672-b270-58b358ef2800` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}] |
| [82000191](82000191/README.md) | John Daly House | Boise | `b936f843-cd88-43f6-b2bd-c64e63002de3` | finished | PASS | 4.0 |
| [82000192](82000192/README.md) | Dr. James Davies House | Boise | `82b63f3e-190a-4db5-956c-c1b9140655d2` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/3/4 = 3.40'}, {'label': 'Final', 'scores': '4/3/4/3/4 = 3.60'}] |
| [82000193](82000193/README.md) | R. K. Davis House | Boise | `7ad13da6-66b2-4e0f-9fc3-fbe48a75f088` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [82000194](82000194/README.md) | Minnie Preist Dunton House | Boise | `5a15581c-3423-4c9e-87df-b9dac043ad23` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}] |
| [82000195](82000195/README.md) | William Dunbar House | Boise | `c05114a4-9443-40da-976c-9c6e0b81e29f` | finished | PASS | 3.8 |
| [82000196](82000196/README.md) | Pedro Echevarria House | Boise | `5756ba6c-a168-4a50-b1e0-64b97471b3bb` | finished | PASS | 3.6 |
| [82000197](82000197/README.md) | Eichelberger Apartments | Boise | `c95ca852-bb45-48e5-b677-dd38fd8df765` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/3/4 = 3.40'}, {'label': 'Final', 'scores': '4/3/4/3/4 = 3.60'}] |
| [82000198](82000198/README.md) | Fleharty, Alva, House | Boise | `a404811b-ebb9-480d-8700-876df1568994` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/4 = 3.4'}] |
| [82000200](82000200/README.md) | Franklin School | Boise | `ad032eb7-5204-4c1b-b86e-79445a1dafef` | held | HELD | 3.0 |
| [82000201](82000201/README.md) | Friedline Apartments | Boise | `9f643b0f-de51-4572-8675-aef9392483d4` | finished | PASS | 3.8 |
| [82000202](82000202/README.md) | Fritchman, H. K., House | Boise | `dbb6f59e-3319-4639-a9cf-1ca0596d1163` | held | HELD | 2.8 |
| [82000203](82000203/README.md) | Gakey, J. H., House | Boise | `bd6f1dd3-6262-4091-ba0b-e9e89f6ab4cd` | held | HELD | 3.0 |
| [82000206](82000206/README.md) | Guernsey Dairy Milk Depot | Boise | `74527ad6-828d-4b1b-a605-181c3ae6b029` | held | HELD | 2.8 |
| [82000207](82000207/README.md) | Haines, John, House | Boise | `1f90e9f5-fa70-4a9e-a384-a79eba1304db` | held | HELD | 2.8 |
| [82000208](82000208/README.md) | Hays, Samuel, House | Boise | `dfcc0799-8def-4187-b1b2-fe3dc80176db` | held | HELD | 2.8 |
| [82000209](82000209/README.md) | Hottes, Fred, House | Boise | `b5c20de3-402e-4ab0-a4c6-f5ccb0d6d463` | held | HELD | 3.2 |
| [82000210](82000210/README.md) | Hunt, E. F., House | Meridian | `256a6824-db98-49d3-8f9c-55b13ec7d219` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/4/4 = 3.6'}] |
| [82000212](82000212/README.md) | Immanuel Methodist Episcopal Church | Boise | `6c59aa9d-87c2-418f-89d8-45a20cb4ae25` | finished | PASS | 3.6 |
| [82000213](82000213/README.md) | Jackson, Orville, House | Eagle | `8465b9e4-be84-48cf-b6bb-1c9067e43f92` | held | HELD | 2.8 |
| [82000214](82000214/README.md) | Jefferson, W. E., House | Boise | `c4bb9779-dd78-4d54-9ee4-58f9b3d95018` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/4 = 3.4'}] |
| [82000215](82000215/README.md) | Johnson, J. M., House | Boise | `4ffdac85-732b-4e67-aa89-0dc2d490d1e9` | held | HELD | 2.8 |
| [82000216](82000216/README.md) | Jones, T. J., Apartments | Boise | `780b6419-5a95-4670-82f3-c7d9df5ac196` | finished | PASS | 3.6 |
| [82000217](82000217/README.md) | Kieldson Double House | Boise | `5b8a4cd1-9e43-47ac-b592-1de28506582d` | held | HELD | 3.2 |
| [82000220](82000220/README.md) | Lowell School | Boise | `87c7c01a-e364-4984-9a26-de15878e56b8` | held | HELD | 3.0 |
| [82000221](82000221/README.md) | Marks, M. J., House | Boise | `be0e8054-6cf8-4711-a872-715c83282632` | finished | PASS | 3.6 |
| [82000222](82000222/README.md) | McElroy, H. E., House | Boise | `5cb143dd-daab-4a08-b816-8ef76f66753c` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2/4 = 3.00'}] |
| [82000224](82000224/README.md) | Mickle, Willis, House | Boise | `d63d7227-12c6-46f8-83d4-93690fa37022` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2/3 = 2.80'}] |
| [82000226](82000226/README.md) | Morris Hill Cemetery Mausoleum | Boise | `4dca9449-87b3-40a5-af8a-23234c6daaff` | finished | PASS | 4.0 |
| [82000227](82000227/README.md) | Neal, Halbert F. and Grace, House | Meridian | `bda20a00-ef45-4dc6-a0c1-4ed606c19b4e` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2/2 = 2.60'}] |
| [82000229](82000229/README.md) | Neitzel, H. R., House | Boise | `de14d633-72c7-4aea-a7ce-5416d3e00a0f` | held | HELD | [{'label': 'Final', 'scores': '2/3/2/3/2 = 2.40'}] |
| [82000230](82000230/README.md) | Nixon, Axel, House | Boise | `757f8cf1-37a9-4c5e-8522-e435f991a94f` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}] |
| [82000231](82000231/README.md) | Parker, John, House | Boise | `fdac21e0-e221-4eef-be56-73271e9ba8c6` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/2/2 = 2.40'}] |
| [82000232](82000232/README.md) | Paynton, Charles, House | Boise | `c799eef2-7090-4758-b9ea-f6fbf060f8e7` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/3 = 3.20'}, {'label': 'Final', 'scores': '4/3/4/3/3 = 3.40'}] |
| [82000236](82000236/README.md) | Roosevelt School | Boise | `984a4f26-f3d7-4400-9f0e-a2791ffe17e5` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/4/2 = 3.20'}] |
| [82000237](82000237/README.md) | Rosedale Odd Fellows Temple | Boise | `469c4b8d-8e6c-4544-bee6-6752ce91a217` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/3/2 = 3.20'}] |
| [82000238](82000238/README.md) | Rossi, Mrs. A. F., House | Boise | `2de932d2-3af5-4766-a5f8-4ee0ffc5167d` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/4/4 = 3.20'}, {'label': 'Final', 'scores': '4/3/3/3/4 = 3.40'}] |
| [82000239](82000239/README.md) | Schmelzel, H. A., House | Boise | `01f62a09-b364-4a67-b89a-546d01c49168` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/2/4 = 3.20'}, {'label': 'Final', 'scores': '4/3/4/3/4 = 3.60'}] |
| [82000240](82000240/README.md) | Schreiber, Adolph, House | Boise | `7b33cdde-6005-4b54-986e-81c25e63a0a1` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/3/2 = 3.20'}] |
| [82000241](82000241/README.md) | Sidenfaden, William, House | Boise | `a4c57932-3bee-444d-9b2d-2ff5a35be460` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2/2 = 2.60'}] |
| [82000242](82000242/README.md) | Simpson, W. A., House | Boise | `bea8bb31-5068-43f4-8b75-9d5af7fdd0a0` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2/2 = 2.60'}] |
| [82000243](82000243/README.md) | South Boise Fire Station | Boise | `630c5376-9913-4e6e-943a-776753188cd3` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/2/2 = 2.80'}] |
| [82000244](82000244/README.md) | St. Alphonsus' Hospital Nurses' Home and Heating Plant/Laundry | Boise | `c5ecc6f3-6af5-4036-b72e-bda539d92320` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
| [82000245](82000245/README.md) | St. John's Cathedral Block | Boise | `8f21b3b3-d99f-429e-bf06-4896c6af46fa` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/3 = 2.80'}] |
| [82000246](82000246/README.md) | St. Mary's Catholic Church | Boise | `15e10498-f2c7-48f5-9bcf-246fa4d947be` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/4/2 = 3.20'}] |
| [82000248](82000248/README.md) | Stephan, Louis, House | Boise | `f2884a65-d97d-479f-bb33-abc7dc9e413d` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/3/4 = 3.60'}] |
| [82000249](82000249/README.md) | Tourtellotte, John, Building | Boise | `b4f25cb5-e14d-4b73-ba4e-e73051440877` | finished | PASS | 3.6 |
| [82000250](82000250/README.md) | Ustick School | Boise | `3f196087-7a72-411b-9c95-004c4b971b83` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/2 = 3.00'}] |
| [82000251](82000251/README.md) | Wallace, J. N., House | Boise | `a7f16651-dea5-436f-a367-3e2be63dee2d` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}] |
| [82000252](82000252/README.md) | Waymire, C. H., Building | Boise | `6d8d0a8f-c902-4344-a086-60c6aa2e59d9` | finished | PASS | 3.6 |
| [82000253](82000253/README.md) | Welch, Edward, House | Boise | `039506f4-23fc-47d1-83b5-87a3b3627956` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/2 = 2.60'}] |
| [82000254](82000254/README.md) | Wellman Apartments | Boise | `2a4e2123-c753-435a-bd6e-3f7e5ada0c4c` | finished | PASS | 3.6 |
| [82000256](82000256/README.md) | Wolters Double Houses | Boise | `1a03603b-54a9-4782-9a06-d0c729678a37` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}] |
| [82000257](82000257/README.md) | Zurcher Apartments | Boise | `f4273f62-1dbf-4b93-aa86-a0b4a92db045` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
| [82002504](82002504/README.md) | Murphy, Daniel F., House | Boise | `df026301-e37c-41db-bb8c-3e4788479f47` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/4 = 3.40'}, {'label': 'Final', 'scores': '4/3/3/4/4 = 3.60'}] |
| [83000256](83000256/README.md) | Funsten, Bishop, House | Boise | `ea598426-7a44-48bd-bc29-ba533a396b98` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/3/4 = 3.40'}, {'label': 'Final', 'scores': '4/3/3/4/4 = 3.60'}] |
| [83000257](83000257/README.md) | Pierce-Borah House | Garden City | `4604c429-c53b-4776-b2c5-bd03910bf248` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/3 = 3.20'}, {'label': 'Final', 'scores': '4/3/3/4/3 = 3.40'}] |
| [83000258](83000258/README.md) | Smith, Nathan, House | Boise | `630c5376-9913-4e6e-943a-776753188cd3` | held | PASS | [{'label': 'Final', 'scores': '4/3/4/3/4 = 3.60'}] |
| [86000438](86000438/README.md) | Goreczky, Anton, House | Boise | `7cfbe96f-9019-4130-b223-7590464b57b9` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [90001731](90001731/README.md) | Villeneuve, Charles and Martha, House | Eagle | `38818590-317a-449d-86a5-d351ad9bc264` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [96001506](96001506/README.md) | Tolleth House | Meridian | `28e716b9-c922-492d-92ba-19eaef27900c` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [96001590](96001590/README.md) | Sensenig, Emerson and Lucretia, House | Boise | `7d360348-810c-4e56-8869-fc9637030cca` | held | HELD | [{'label': 'Final', 'scores': 'M4/O4/F4/Mat3/FP3 = 3.60'}] |
| [96001591](96001591/README.md) | Idaho State Forester's Building | Boise | `65e1d3db-3c6f-40b7-a550-fef5ca40a1c6` | held | PASS | — |
| [97001609](97001609/README.md) | Boulevard Mo-tel | Boise | `f3e207f3-bcec-49b8-82a9-9ef59c80c686` | held | PASS | [{'label': 'Final', 'scores': 'M4/O4/F3/Mat3/FP4 = 3.60'}] |
| [99000253](99000253/README.md) | Idaho National Guard Armory | Boise | `96f6a38a-c5e9-4000-88a5-e4ec0c3f3b34` | held | PASS | — |
| [99000415](99000415/README.md) | Lilyquist--Christianson Building | Kuna | `6b818102-32e0-4ccb-a178-4c4e889467ef` | held | PASS | [{'label': 'Final', 'scores': 'M4/O4/F3/Mat4/FP3 = 3.60'}] |
| [99001415](99001415/README.md) | O'Farrell, John A., Cabin | Boise | `39ecb064-eb34-4a3e-bc39-750591cad29e` | held | PASS | — |

## Census refs without a sculpt script yet

- 01000980 Ninth Street Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 03000122 Mittleider Farmstead Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100001021 Sonner--Osier Farmstead Historic District — status unmatched, held: no defensible footprint: nearest candidate 18.2m score 21.8
- 100003243 Firebird Raceway — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100004673 Forty-Four and Sixty-Six Service Station — status unmatched, held: no defensible footprint: nearest candidate 8.0m score 32.0
- 100008162 South Municipal Pool — status unmatched, held: no defensible footprint: nearest candidate 31.7m score 8.3
- 100008169 Lowell Municipal Pool — status unmatched, held: no defensible footprint: nearest candidate 31.3m score 8.7
- 100008236 Owyhee Motorcycle Club — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100008284 Meridian Speedway — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 16000176 Whitehead, William, House — status unmatched, held: no defensible footprint: nearest candidate 19.6m score 20.4
- 72000432 Congregation Beth Israel Synagogue — status unmatched, held: no defensible footprint: nearest candidate 32.1m score 7.9
- 72000433 Fort Boise — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 72000435 Oregon Trail — status unmatched, held: site: tier S, never forced into a building footprint
- 74000729 Old Idaho State Penitentiary — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 76000663 Boise Capitol Area District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 76000666 Diversion Dam and Deer Flat Embankments — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 76000667 Swan Falls Dam and Power Plant — status unmatched, held: structure: tier S, never forced into a building footprint
- 77000448 Boise Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 77000450 South Eighth Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 77000451 West Warm Springs Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78001036 State Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78001037 Barber Dam and Lumber Mill — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79000766 O'Farrell, John A., House — status unmatched, held: no defensible footprint: nearest candidate 332.8m score 0.0
- 80001286 Harrison Boulevard Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80001287 Warm Springs Avenue Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80001290 Lower Main Street Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82000176 Ada Odd Fellows Temple — status unmatched, held: no defensible footprint: nearest candidate 28.8m score 11.2
- 82000178 Allsup, Marion, House — status unmatched, held: no defensible footprint: nearest candidate 1.3m score 38.7
- 82000179 Beck, Albert, House — status unmatched, held: no defensible footprint: nearest candidate 27.7m score 12.3
- 82000183 Burnett, H. C., House — status unmatched, held: no defensible footprint: nearest candidate 0.0m score 90.0
- 82000184 Bryant, H. H., Garage — status unmatched, held: no defensible footprint: nearest candidate 22.9m score 17.1
- 82000189 Cole School and Gymnasium — status unmatched, held: no defensible footprint: nearest candidate 449.9m score 0.0
- 82000199 Fort Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82000204 Garfield School — status unmatched, held: no defensible footprint: nearest candidate 7.7m score 32.3
- 82000205 Green, John, Mausoleum — status unmatched, held: no defensible footprint: nearest candidate 529.8m score 0.0
- 82000211 Hyde Park Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82000218 Kinney, Joseph, Mausoleum — status unmatched, held: no defensible footprint: nearest candidate 30.6m score 9.4
- 82000219 Longfellow School — status unmatched, held: no defensible footprint: nearest candidate 1.4m score 38.6
- 82000223 Meridian Exchange Bank — status unmatched, held: no defensible footprint: nearest candidate 22.2m score 17.8
- 82000225 Mitchell Hotel — status unmatched, held: no defensible footprint: nearest candidate 194.9m score 15.4
- 82000228 Neal, W. Scott, House — status unmatched, held: no defensible footprint: nearest candidate 2.5m score 37.5
- 82000233 Pierce Park School — status unmatched, held: no defensible footprint: nearest candidate 330.0m score 42.0
- 82000234 Regan, John, American Legion Hall — status unmatched, held: no defensible footprint: nearest candidate 6.2m score 33.8
- 82000235 Reiger, Fred, Houses — status unmatched, held: no defensible footprint: nearest candidate 1.7m score 38.3
- 82000247 St Paul Missionary Baptist Church — status unmatched, held: no defensible footprint: nearest candidate 1.3m score 38.7
- 82000255 Whitney School — status unmatched, held: no defensible footprint: nearest candidate 4.8m score 65.2
- 84000989 MacMillan Chapel — status unmatched, held: no defensible footprint: nearest candidate 6.9m score 57.3
- 90001717 Capitol Boulevard Memorial Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 94001363 Spaulding, Almon W. and Dr. Mary E., Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 99000852 Boise City-Silver City Road--Fick Property Segment — status unmatched, held: site: tier S, never forced into a building footprint
