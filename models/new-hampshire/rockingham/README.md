# Rockingham County, New-Hampshire — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-hampshire-rockingham-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 133 · sculpt scripts: 89 · packages built: 89 · package failures: 0 · census refs without sculpt: 44
- Index counts: `{"entries": 133, "finished": 58, "held": 32, "queued": 0, "unmatched": 43, "publishableRefs": 58}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00001465](00001465/README.md) | Danville Town House | Danville | `86865271-ab77-4cc4-affa-6e9cc9c344b2` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/4 = 3.80'}] |
| [01001352](01001352/README.md) | St. Andrew's By-The-Sea | Rye | `d36e17bf-aac1-4784-af43-5cf0c87994d8` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/3/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/4/3/4 = 3.80'}] |
| [02000168](02000168/README.md) | James, Benjamin, House | Hampton | `15d3abd5-c890-44f2-9c82-840cf41699c5` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/3/4/3 = 3.60'}] |
| [03000925](03000925/README.md) | Freewill Baptist Church--Peoples Baptist Church--New Hope Church | Portsmouth | `768257f0-5eff-48fe-a76a-eee98a12fdcb` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/3/4 = 3.80'}] |
| [04000963](04000963/README.md) | Stevens Memorial Hall | Chester | `d91dec99-069b-48b1-ad5b-889c7552448c` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/4/4/3/3 = 3.40'}] |
| [07000948](07000948/README.md) | Smyth Public Library | Candia | `8f17a5ca-3078-4d03-8c46-1d6d0b0c6fe2` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/2/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/4 = 4.00'}] |
| [09000816](09000816/README.md) | Portsmouth Harbor Light | New Castle | `98f7ef28-c50d-4714-a72a-46fa6ad89412` | finished | PASS | [{'label': 'Final', 'scores': '3/3/2/4/4 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/3/4/4/4 = 3.80'}] |
| [100001621](100001621/README.md) | Emery Farm | Stratham | `f757b639-ff0e-4aaa-9204-7b365872a64d` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/2 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/4/3/3/2 = 3.00'}] |
| [10000187](10000187/README.md) | Newington Railroad Depot | Newington | `43ee84a6-3cc2-4e9c-9245-bf8220d778cc` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/4 = 3.60'}] |
| [100003597](100003597/README.md) | Scamman Farm | Stratham | `aad26bad-1491-42b8-828d-007570dad8fb` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/4/4/3/2 = 3.20'}] |
| [100005160](100005160/README.md) | Kensington Social Library | Kensington | `4cb8557c-1995-49f0-b60e-7e70de63d96f` | held | HELD | [{'label': 'Final', 'scores': '2/3/2/2/3 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [100005705](100005705/README.md) | Rye Town Hall | Rye | `e446ab02-d65e-4067-990a-c5cbdd6a423f` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/4 = 3.80'}] |
| [100012683](100012683/README.md) | Boardman, Langley, House | Portsmouth | `82a9a249-b075-49fb-8979-2ec1d3d728b6` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/4 = 3.80'}] |
| [13000006](13000006/README.md) | North Hampton Town Hall | North Hampton | `07391a9b-75c8-48b5-ba04-e1def2ba76f8` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/4 = 3.80'}] |
| [13000007](13000007/README.md) | North School | Kensington | `e01f1554-a6fd-4a9b-945c-3af55590c6f6` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/3/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/3/4/3 = 3.60'}] |
| [13000008](13000008/README.md) | Union Meetinghouse--Universalist Church | Kensington | `63ed3663-4ae9-4e62-8d3c-9202c0f6b87f` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/4 = 4.00'}] |
| [13000974](13000974/README.md) | Beach Club, The | Rye | `3f804bc5-05a1-4731-bb99-d8f54759f3a7` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2/2 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2 = 2.80'}] |
| [13001149](13001149/README.md) | North Hampton Library | North Hampton | `1e3ca6d9-aabf-4f58-b0c4-5f2ac89b7e53` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2/3 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [14000844](14000844/README.md) | Bartlett--Cushman House | Stratham | `198e9f07-63cd-4688-b1f8-332550827b1b` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
| [14001241](14001241/README.md) | New Castle Congregational Church | New Castle | `9dfd7b87-e3ec-4a9e-a185-ba27ac2a8ca5` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/4/3/3/3 = 3.20'}] |
| [16000144](16000144/README.md) | Centennial Hall | North Hampton | `08609d8b-db71-4346-975f-8ee2bbdcc2db` | finished | PASS | [{'label': 'Final', 'scores': '2/4/3/4/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/3/4/4 = 3.80'}] |
| [66000028](66000028/README.md) | MacPheadris--Warner House | Portsmouth | `2c972dff-7647-49ff-953a-5956ce6ce9c3` | finished | PASS | [{'label': 'Final', 'scores': '2/3/3/3/4 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/4/3/3/4 = 3.60'}] |
| [68000009](68000009/README.md) | Jackson, Richard, House | Portsmouth | `e1f7d328-510f-43a4-a34f-ad937819295a` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [68000010](68000010/README.md) | Moffatt--Ladd House | Portsmouth | `dea37a15-bb9b-483d-b1ed-37e11e658c39` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/3/3/3/3 = 3.20'}] |
| [68000011](68000011/README.md) | Wentworth--Coolidge Mansion | Portsmouth | `b553115e-95a1-40f9-b361-16d7633e171f` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/2/2 = 2.20'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [68000012](68000012/README.md) | Wentworth--Gardner House | Portsmouth | `a9141d6f-36b4-4732-8248-87fa5aeefa77` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/3/4 = 3.60'}] |
| [71000050](71000050/README.md) | Bartlett, Josiah, House | Kingston | `fdbd2272-cebb-417c-a0f4-e8378c72aa92` | held | HELD | [{'label': 'Final', 'scores': '2/4/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/3/3/4/2 = 3.20'}] |
| [71000051](71000051/README.md) | Dudley House | Exeter | `b475d204-92ec-4375-a9aa-52466bf6b558` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/3/4 = 3.80'}] |
| [71000052](71000052/README.md) | First Church | Exeter | `4eaea3da-a643-4db3-8d05-a9477e3d796e` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/3 = 3.80'}] |
| [71000053](71000053/README.md) | Thornton, Matthew, House | Derry Village | `56842804-33d2-4a18-adc1-7ee7cfb36b74` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/4/3/4/3 = 3.60'}] |
| [72000084](72000084/README.md) | Jones, John Paul, House | Portsmouth | `1dce00a5-c559-4e56-85d6-d04f29a3ce3d` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/4/3/4/4 = 3.80'}] |
| [72000087](72000087/README.md) | Sherburne, Henry, House | Portsmouth | `656e0c33-b0cd-4e37-8cda-90cc459b8bfc` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/4/3/4/3 = 3.60'}] |
| [72000088](72000088/README.md) | Smith, Simeon P., House | Portsmouth | `c78b8136-24c0-4513-a2da-78d08763b48c` | held | HELD | [{'label': 'Final', 'scores': '2/3/2/3/2 = 2.40'}, {'label': 'Re-Judge', 'scores': '4/4/3/3/2 = 3.20'}] |
| [73000167](73000167/README.md) | Beck, Samuel, House | Portsmouth | `d1919438-d019-4adb-b886-42d2ce688cdb` | finished | PASS | [{'label': 'Final', 'scores': '4/2/3/3/4 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/4/3/3/4 = 3.60'}] |
| [73000170](73000170/README.md) | Hart, Phoebe, House | Portsmouth | `1f8e4f79-7c11-4850-9a87-9b7b618a7af5` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/4/3/4/3 = 3.40'}] |
| [73000171](73000171/README.md) | Portsmouth Athenaeum | Portsmouth | `7af756dd-cb37-4eb1-a1e5-bde20cef5d39` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/3/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/4/3/4/3 = 3.60'}] |
| [73000172](73000172/README.md) | Portsmouth Public Library | Portsmouth | `14e36d4b-c9f6-4ee4-9da6-e451be03e480` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/4/3/4/3 = 3.40'}] |
| [73000173](73000173/README.md) | Shapley Town House | Portsmouth | `51afea7c-491f-4d6f-800e-6a676381a8ce` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/4 = 3.60'}] |
| [73000174](73000174/README.md) | Weare, Gov. Meshech, House | Hampton Falls | `ef1a87ce-f4a3-41fe-9009-d01890df1186` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/3 = 3.80'}] |
| [73000175](73000175/README.md) | Gov. John Wentworth House | Portsmouth | `dbd1030f-d6dd-439d-9512-cebc1006a104` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/4/4/3 = 3.40'}] |
| [74000197](74000197/README.md) | Gov. John Langdon Mansion | Portsmouth | `10ab1f72-a912-4aa3-90fa-46adafce0ac9` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/3 = 3.80'}] |
| [74002055](74002055/README.md) | Ladd-Gilman House | Exeter | `e51061b0-5fce-47b5-b9d6-8cde7d89bbad` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/4/3/4/3 = 3.60'}] |
| [75000131](75000131/README.md) | Weeks House | Greenland | `5bc05593-ddf4-4758-8e59-81384c80aabe` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/4 = 4.00'}] |
| [76000131](76000131/README.md) | Gilman Garrison House | Exeter | `198109f6-a7e2-4cb8-8cbc-f7de4ae26263` | finished | PASS | [{'label': 'Final', 'scores': '3/3/2/3/4 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/3/4/4/4 = 3.80'}] |
| [76000132](76000132/README.md) | George Rogers House | Portsmouth | `2ee87c59-6021-4a22-8dbf-b5616ad35280` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/2 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/4/4/3/2 = 3.20'}] |
| [76000133](76000133/README.md) | Rundlet-May House | Portsmouth | `8fdeb48d-4d69-484b-9765-6f92e032ce3d` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/4 = 3.80'}] |
| [78000219](78000219/README.md) | Sandown Old Meetinghouse | Sandown | `034bcf97-031d-4dbd-a858-cc0328c7c076` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/4 = 3.60'}] |
| [78000417](78000417/README.md) | St. John's Church | Portsmouth | `527b4b78-163d-4dcc-a09c-8a1dfe4db65b` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
| [78000418](78000418/README.md) | Stone School | Newmarket | `ae38cb1f-8166-44fc-b8ab-7dea7d8f4e95` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/4/3 = 3.4'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/2 = 3.60'}] |
| [79000204](79000204/README.md) | First Universalist Church | Kingston | `d4bc45b6-351d-45ef-a2de-dcc465169b41` | finished | PASS | [{'label': 'Final', 'scores': '3/4/4/3/4 = 3.8'}] |
| [79000205](79000205/README.md) | Larkin--Rice House | Portsmouth | `9f1b08db-c90c-493d-a765-8dfb1fb84f51` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/4/3 = 3.4'}, {'label': 'Re-Judge', 'scores': '4/3/3/4/3 = 3.40'}] |
| [79000206](79000206/README.md) | Locke, Elijah, House | Rye | `c0f23819-53a6-47ba-9cdf-2101134f3278` | finished | PASS | [{'label': 'Final', 'scores': '3/2/3/4/4 = 3.2'}, {'label': 'Re-Judge', 'scores': '3/4/4/4/4 = 3.80'}] |
| [79000207](79000207/README.md) | New Hampshire Bank Building | Portsmouth | `0e3e5e2e-8c6f-4d39-8125-d6f22005bc38` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/3/3 = 3.2'}, {'label': 'Re-Judge', 'scores': '3/4/4/4/3 = 3.60'}] |
| [79000208](79000208/README.md) | Northwood Congregational Church | Northwood | `cfb0bf7a-70ea-44ec-a22e-c086d54503ce` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/4/3 = 3.4'}, {'label': 'Re-Judge', 'scores': '4/4/3/4/3 = 3.6'}] |
| [79000209](79000209/README.md) | Raymond Boston and Maine Railroad Depot | Raymond | `c5f0e501-f224-42df-8be6-50ba0aaab71e` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/3/4 = 3.6'}] |
| [79000210](79000210/README.md) | South Parish | Portsmouth | `cd16228c-55a1-4843-b06e-37cd8d938290` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/3 = 3.8'}] |
| [80000297](80000297/README.md) | Atkinson Academy School | Atkinson | `a4162ba7-3b3e-405b-a009-49c09d29bcc1` | held | HELD | [{'label': 'Final', 'scores': '2/4/3/4/2 = 3.0'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/2 = 3.6'}] |
| [80000298](80000298/README.md) | Dame School | Nottingham | `4abf1c03-ff3d-48e7-a3d9-9d87bb030ac8` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/4 = 4.0'}] |
| [80000300](80000300/README.md) | Greeley House | East Kingston | `8f15b10e-0b87-4075-90ea-343b07b0538f` | finished | PASS | [{'label': 'Final', 'scores': '2/4/3/3/3 = 3.0'}, {'label': 'Re-Judge', 'scores': '4/4/3/4/3 = 3.6'}] |
| [80000301](80000301/README.md) | Hampstead Meetinghouse | Hampstead | `3c8b678b-2cb5-40ca-bc78-a102a1a2aade` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/4 = 3.8'}] |
| [80000304](80000304/README.md) | Sewall, Edward, Garrison | Exeter | `88f9df26-1336-4388-9231-07460c169cdc` | held | HELD | [{'label': 'Final', 'scores': '2/3/2/3/2 = 2.40'}, {'label': 'Re-Judge', 'scores': '4/3/3/3/2 = 3.0'}] |
| [80000305](80000305/README.md) | Square Schoolhouse | Nottingham | `9c027dc8-6e31-4025-bde0-22ec19a79fae` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/5 = 4.00'}] |
| [80000306](80000306/README.md) | Samuel Tenney House | Exeter | `c7dcd8c1-b8df-43fe-b7a5-87f08277e5f6` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/3 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/4/3/3 = 3.2'}] |
| [80000307](80000307/README.md) | Town House (Deerfield Town Hall) | Deerfield | `87e64114-e0c3-48e5-a7f3-be2029e70dc1` | finished | PASS | [{'label': 'Final', 'scores': '3/2/3/4/2 = 2.80'}, {'label': 'Re-Judge', 'scores': '4/4/3/4/3 = 3.6'}] |
| [80000420](80000420/README.md) | Parsons Homestead | Rye | `9d69f092-b1e0-4468-ab4a-edc50aa66afc` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/4/4/3/3 = 3.4'}] |
| [81000076](81000076/README.md) | Nichols Memorial Library | Kingston | `fe764739-5a9f-4a3a-a5c9-2d157e695dc2` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/3/4 = 3.60'}] |
| [82000624](82000624/README.md) | Reuben Lamprey Homestead | Hampton | `7ab00116-983c-4dbc-a584-ae79517f42f2` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
| [82000625](82000625/README.md) | Watson Academy | Epping | `bda3987f-8c27-4cc9-92fe-36dea0124ce7` | held | HELD | [{'label': 'Final', 'scores': '2/3/2/3/4 = 2.80'}, {'label': 'Re-Judge', 'scores': '4/3/3/3/4 = 3.4'}] |
| [82001693](82001693/README.md) | Rockingham Hotel | Portsmouth | `668b6687-2f50-4390-99ea-5fb900e28119` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/2/3 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/4/3/3/3 = 3.2'}] |
| [82001694](82001694/README.md) | Searles School and Chapel | Windham | `3d96e41d-9102-49fa-8fe2-c763e1571831` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/3/4 = 2.80'}, {'label': 'Re-Judge', 'scores': '4/3/3/3/4 = 3.40'}] |
| [82001875](82001875/README.md) | Adams Memorial Building | Derry | `628df82c-7852-484f-b95f-b36a52faf0ef` | held | HELD | [{'label': 'Final', 'scores': '2/3/3/2/2 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [82001876](82001876/README.md) | Danville Meetinghouse | Danville | `8ae69028-bede-4aaf-9b43-879c39d46607` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/4 = 3.80'}] |
| [83001144](83001144/README.md) | Crockett, John, House | Stratham | `dd2b929d-451e-4222-8542-8d921d685c2e` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/3/5 = 3.80'}] |
| [83001148](83001148/README.md) | Lane, Deacon Samuel and Jabez, Homestead | Stratham | `6545b4ab-e70e-43ea-95c9-b3c58ba33127` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '3/4/3/4/3 = 3.40'}] |
| [83001151](83001151/README.md) | Wiggin, Cornet Thomas, House | Stratham | `7d4f21e9-956b-4f2a-96f5-78e44fbd4399` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/3/4 = 3.60'}] |
| [84000558](84000558/README.md) | Unitarian Church | Hampton Falls | `a14f34b8-f58b-4f25-bbb1-2bb69a4be65c` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
| [84003228](84003228/README.md) | Franklin Block | Portsmouth | `cf183f7e-0637-4133-a04b-36e73da17fe7` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/4/3/4/3 = 3.60'}] |
| [84003233](84003233/README.md) | Sanborn Seminary | Kingston | `3cd8e14a-08cc-45a7-9ce1-ac5c43b4d5be` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/5 = 3.80'}] |
| [85001195](85001195/README.md) | Haven--White House | Portsmouth | `ae97f47a-3830-4488-8eb8-75f43574bc44` | held | HELD | [{'label': 'Final', 'scores': '2/3/3/4/2 = 2.80'}, {'label': 'Re-Judge', 'scores': '4/3/3/4/3 = 3.40'}] |
| [85002184](85002184/README.md) | Moses--Kent House | Exeter | `7d8fe94d-275e-4ebe-8534-905991b989ee` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/4/3/3/4 = 3.40'}] |
| [85003359](85003359/README.md) | Porter, General, House | Portsmouth | `ae97f47a-3830-4488-8eb8-75f43574bc44` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/3 = 3.80'}] |
| [86000281](86000281/README.md) | Young, Gen. Mason J., House | Londonderry | `1cbd171d-f734-4e03-bda8-e879b7d198c7` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/4/3 = 3.20'}] |
| [86001231](86001231/README.md) | Chester Congregational Church | Chester | `ade530cd-9c4c-489b-a925-d856e1481669` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/4/4 = 3.60'}] |
| [87002069](87002069/README.md) | Prescott, Benjamin Franklin, House | Epping | `0c0227d9-4222-4022-a3ab-a70e2dca6260` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/3/4 = 3.60'}] |
| [88000659](88000659/README.md) | Gilman, Maj. John, House | Exeter | `f805e7ef-2b59-4ae0-b1b2-1c9f31c890aa` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/4/3 = 3.4'}, {'label': 'Re-Judge', 'scores': '3/4/4/4/3 = 3.60'}] |
| [93000461](93000461/README.md) | Fremont Meeting House | Fremont | `7ed22f88-bdd7-4dfd-a82a-00a1e3243b31` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/3 = 3.8'}] |
| [93001381](93001381/README.md) | Wiggin Memorial Library | Stratham | `66771062-8dd6-4297-a94b-f0d82f03e2dd` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/4 = 4.0'}] |
| [96000954](96000954/README.md) | Portsmouth Cottage Hospital | Portsmouth | `49de3f1b-1070-45b1-ae2b-b548534a70e7` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.2'}, {'label': 'Re-Judge', 'scores': '3/4/3/4/3 = 3.40'}] |
| [96000955](96000955/README.md) | Elkins, John, Farmstead | Danville | `96727327-0841-46cf-8f51-69a11a738a53` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/3 = 3.4'}, {'label': 'Re-Judge', 'scores': '4/4/3/4/3 = 3.60'}] |

## Census refs without a sculpt script yet

- 02000958 Deerfield Center Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 06000869 Atlantic Heights Development — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 10000188 Pulpit Rock Base-End Station (N. 142) — status unmatched, held: structure: tier S, never forced into a building footprint
- 100002974 Armstrong Memorial Building — status unmatched, held: tier B (tranche-notes rockingham-0, point ~330m off, rematch owed): nearest candidates 191.4m+ score 0, no convergence for Armstrong Memorial Building, 3 N Lowell Rd
- 100005162 Old Deerfield Center Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100007290 Plains Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 100009402 Scammon Farm Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100010487 Kensington Town Center Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 11000190 Salem Common Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 16000645 Drake Farm — status unmatched, held: tier B (tranche-notes rockingham-2, rematch flag): nearest candidate 179.4m score 30 (606.1m2), rest 242.5m+, no convergence for Drake Farm, 148 Lafayette Rd
- 68000008 Frost, Robert, Homestead — status unmatched, held: tier B (tranche-notes rockingham-2, rematch flag): nearest candidate 88.3m score 30 (314.0m2), rest 232.9m+, no convergence for Robert Frost Homestead
- 71000077 Whidden-Ward House — status unmatched, held: tier B (tranche-notes rockingham-3, The Hill shared generic point, address rematch owed): nearest candidates 20.5m Residence Inn 2469.1m2 wrong identity / 24.6m 88.9m2, no defensible Whidden-Ward House footprint forced
- 72000081 Hart, Jeremiah, House — status unmatched, held: tier B (tranche-notes rockingham-3, The Hill shared generic point, address rematch owed): nearest candidates 30.0m 430.2m2 / 39.4m 88.9m2 unnamed, no defensible Jeremiah Hart House footprint forced
- 72000082 Hart, John, House — status unmatched, held: tier B (tranche-notes rockingham-3, The Hill shared generic point, address rematch owed): nearest candidates 30.0m 430.2m2 / 39.4m 88.9m2 unnamed, no defensible John Hart House footprint forced
- 72000083 Hart-Rice House — status unmatched, held: tier B (tranche-notes rockingham-3, The Hill shared generic point, address rematch owed): nearest candidates 30.0m 430.2m2 / 39.4m 88.9m2 unnamed, no defensible Hart-Rice House footprint forced
- 72000085 Nutter--Rymes House — status unmatched, held: tier B (tranche-notes rockingham-3, The Hill shared generic point, address rematch owed): 48 School St, nearest candidates 30.0m 430.2m2 / 39.4m 88.9m2 unnamed, no defensible Nutter--Rymes House footprint forced
- 72000086 Pinkham, Daniel, House — status unmatched, held: tier B (tranche-notes rockingham-3, The Hill shared generic point, address rematch owed): nearest candidates 30.0m 430.2m2 / 39.4m 88.9m2 unnamed, no defensible Daniel Pinkham House footprint forced
- 72000112 Neal, James, House — status unmatched, held: tier B (tranche-notes rockingham-4): 74 Deer St on same generic Hill point, nearest candidates 30.0m 430.2m2 unnamed / 138.2m Deer Street Pump Station wrong identity, no defensible James Neal House footprint forced
- 73000168 Benedict House — status held, held: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues; shared merged complex: 73000168 Benedict House modelled once under 73000172 Portsmouth Public Library (both point-in-footprint score 90, 721.9m2), no separate sculpt dir
- 73000169 Fort Constitution — status unmatched, held: site: tier S, never forced into a building footprint
- 73000270 Front Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 75000236 Strawberry Banke Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78000218 Old North Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 79000203 Chester Village Cemetery — status unmatched, held: structure: tier S, never forced into a building footprint
- 79000319 Wentworth--Gardner and Tobias Lear Houses — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80000299 Exeter Waterfront Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80000302 Newmarket Industrial and Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80000303 Plaistow Carhouse — status unmatched, held: tier B recorded (tranche-notes rockingham-7: demolished, no tier stated): Plaistow Carhouse demolished, 4.2m candidate 115.6m2 not forced as the historic carhouse
- 82001695 South Meetinghouse — status unmatched, held: tier B recorded (tranche-notes rockingham-8 unmatched, no tier stated): nearest candidates 159.4m Walsh House / 196.7m Cotton Tenant House / 219.5m Thomas Hough House, all named others, no defensible South Meetinghouse footprint forced
- 82004991 East Derry Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83001145 Currier, Capt. Jonathan, House — status unmatched, held: tier B recorded (tranche-notes rockingham-8 unmatched, no tier stated): nearest candidates 151.3m+ score 0, no convergence for Capt. Jonathan Currier House, Hilldale Ave
- 83001146 Highland Road Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83001147 Jewell Town District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83001149 Smith's Corner Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83001150 Town Center Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83001152 Woodman Road Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86002167 Sandown Depot, Boston and Maine Railroad — status unmatched, held: tier B (tranche-notes rockingham-9): nearest candidate 30.5m score 9.5 (350.4m2 unnamed), next 141.5m+, no size/name convergence for Sandown Depot, Depot Rd
- 86003516 Exeter Waterfront Commercial Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87002106 Newington Center Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88000191 Elm Farm — status unmatched, held: tier C recorded (tranche-notes rockingham-9: no candidates): no candidate footprint within 300m of NRHP point for Elm Farm, 599 Main St
- 89001077 USS Alabacore — status unmatched, held: structure: tier S, never forced into a building footprint
- 90000873 Margeson, Richman, Estate — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 91000665 Newington Center Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 99000668 Little Boar's Head Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
