# Hillsborough County, New-Hampshire — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-hampshire-hillsborough-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 112 · sculpt scripts: 72 · packages built: 72 · package failures: 0 · census refs without sculpt: 40
- Index counts: `{"entries": 112, "finished": 48, "held": 24, "queued": 0, "unmatched": 40, "publishableRefs": 48}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000651](00000651/README.md) | Hamblet--Putnam--Frye House | Wilton | `bd4b5ed4-284c-4cc9-a2c2-63050e27c365` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/4 = 3.80'}] |
| [02000957](02000957/README.md) | Brick Schoolhouse | Sharon | `2a53ea9d-dc70-4dba-88dc-cd8c7224bc43` | finished | PASS | [{'label': 'Final', 'scores': '4/5/4/4/4 = 4.20'}] |
| [02000959](02000959/README.md) | Smith, Gov. John Butler, House | Hillsborough | `6792f1c4-476b-4e15-ae21-58ace525cec7` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/3 = 2.80'}, {'label': 'Re-Judge', 'scores': '4/3/3/3/3 = 3.20'}] |
| [02001548](02001548/README.md) | Carpenter and Bean Block | Manchester | `90652711-3097-4bfd-a9b9-13cb09fe0f17` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/4 = 3.60'}] |
| [02001549](02001549/README.md) | Smith and Dow Block | Manchester | `d8a1ff1d-8953-49ff-bbc2-8c745039ceef` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/5 = 3.80'}] |
| [03001283](03001283/README.md) | Nichols, Marion, Summer Home | Hollis | `2eecfca2-d308-4c16-a746-8b1a9ed6a1c7` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/4 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/4 = 3.20'}] |
| [04000150](04000150/README.md) | Sullivan, Roger, House | Manshester | `d642de75-e47d-46cc-90c9-c61d58761af8` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/3/4/3/4 = 3.60'}] |
| [04000587](04000587/README.md) | Dunlap Building | Manchester | `82da02fe-ef0f-45b0-9752-a724584232e8` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/4 = 3.80'}] |
| [07000152](07000152/README.md) | Woodbury, Levi, Homestead | Francetown | `eda7579e-ab07-40ee-9203-4b428668a3ef` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/4 = 3.60'}] |
| [07000551](07000551/README.md) | Temple Town Hall | Temple | `683bef0c-da73-4129-95ef-1df82d2d1556` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/5 = 4.20'}] |
| [07000554](07000554/README.md) | Bedford Presbyterian Church | Bedford | `5976ab42-63d5-4d93-9e5e-1560ff127bcf` | held | HELD | [{'label': 'Final', 'scores': '2/3/3/3/2 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [08001411](08001411/README.md) | Union Chapel | Hillsborough | `13e4bdbd-893a-49a8-89dd-6d5d641e9d1a` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/3/4 = 3.80'}] |
| [09000254](09000254/README.md) | Wilton Town Hall | Wilton | `007659ff-e2d5-4b3c-b593-fe4117f54cd1` | held | HELD | [{'label': 'Final', 'scores': '2/3/3/4/2 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/4/4/2 = 3.20'}] |
| [100008525](100008525/README.md) | Goodell Company Mill | Antrim | `7c40bbe9-b8ab-4284-81b3-ef74010d1aec` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '3/4/3/4/3 = 3.40'}] |
| [100009112](100009112/README.md) | Sullivan House | Manchester | `35b9954e-4601-4f24-8bf4-b70be7a4b2c2` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/3 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/2/3/3 = 2.80'}] |
| [100010318](100010318/README.md) | Mont Vernon Town Hall | Mont Vernon | `1086c914-fee6-4cbb-96b2-0a395770b843` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/4/5 = 4.00'}] |
| [100012252](100012252/README.md) | Kalil House | Manchester | `21aeb13b-b9db-403e-b605-f42c17fb1411` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/3/4 = 2.80'}, {'label': 'Re-Judge', 'scores': '4/3/3/3/4 = 3.40'}] |
| [100012532](100012532/README.md) | First Unitarian Congregational Church | Wilton | `1f7c019a-c904-4780-958d-91b7666d79b2` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/5 = 4.20'}] |
| [11000191](11000191/README.md) | Pelham Library and Memorial Building | Pelham | `0964f8e2-dab1-4664-b3dc-233e35b2658a` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/5 = 4.20'}] |
| [13000383](13000383/README.md) | Hillsborough Mills | Milford | `259219cc-3ffa-427f-8368-8381d4f3cfb5` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/4/2 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/4/3/4/2 = 3.40'}] |
| [66000027](66000027/README.md) | Pierce, Franklin, Homestead | Hillsborough | `bbe1ad50-196f-4915-b637-e8d7cfffe954` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '3/3/3/4/3 = 3.20'}] |
| [71000049](71000049/README.md) | Hunt Memorial Library | Nashua | `cdbb46a1-73da-40a1-b54a-a7156ea2c596` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '3/3/3/4/4 = 3.40'}] |
| [73000165](73000165/README.md) | Peterborough Unitarian Church | Peterborough | `574cbec5-267f-46a9-90d0-262317621d8c` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/3/4 = 3.80'}] |
| [73000166](73000166/README.md) | Stark, Gen. John, House | Manchester | `8c8713f6-4995-4c6b-a89a-1120a3b0f90f` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/2/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/3/4/4 = 3.80'}] |
| [75000123](75000123/README.md) | Athens Building | Manchester | `14bebb19-d914-4dd3-8e36-a926c2d4862a` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.0'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [75000128](75000128/README.md) | Weston Observatory | Manchester | `b00f6bb8-3861-4ba3-a3f9-ef1758d845ae` | finished | PASS | [{'label': 'Final', 'scores': '3/4/2/4/5 = 3.6'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/5 = 4.20'}] |
| [75000232](75000232/README.md) | Ash Street School | Manchester | `36fbe419-6029-4f6c-b7ba-209fbe2115cb` | finished | PASS | [{'label': 'Final', 'scores': '3/3/2/4/3 = 3.0'}, {'label': 'Re-Judge', 'scores': '4/3/4/4/3 = 3.60'}] |
| [75000233](75000233/README.md) | Manchester City Hall | Manchester | `65babc9e-52ce-43be-8a84-39c4689121d9` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/3/5 = 3.8'}] |
| [79000199](79000199/README.md) | Currier Gallery of Art | Manchester | `0a99beeb-d362-4c7b-9116-66ec6df74d4a` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.0'}, {'label': 'Re-Judge', 'scores': '3/3/4/4/2 = 3.20'}] |
| [79003790](79003790/README.md) | Zimmerman House | Manchester | `358e018a-0ef5-46e1-9bd7-f4e1670af013` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/4 = 3.4'}, {'label': 'Re-Judge', 'scores': '3/4/3/3/4 = 3.40'}] |
| [80000289](80000289/README.md) | Abbot House | Nashua | `bf514ada-4aa4-4d38-836d-305212848e71` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/3/4 = 3.6'}] |
| [80000290](80000290/README.md) | All Saints' Church | Peterborough | `1383c53b-f017-4f25-8388-03c0c9d35e75` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.6'}] |
| [80000291](80000291/README.md) | Stark, Gen. George, House | Nashua | `05b02b95-4ab0-47da-bb26-60ab8167cd75` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/4 = 3.8'}] |
| [80000414](80000414/README.md) | Parker's Store | Goffstown | `4d20ee3e-b8bd-46e2-8252-16f1381214ea` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/4 = 3.8'}] |
| [82001680](82001680/README.md) | Barnes, Jonathan, House | Hillsborough Center | `b537ded7-a0df-413b-9f86-11335292adb0` | held | HELD | [{'label': 'Final', 'scores': '4/4/3/4/2 = 3.4'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/2 = 3.60'}] |
| [82001681](82001681/README.md) | Cragin, Daniel, Mill | Wilton | `0ff25780-190d-46fa-a7ac-5e11cbf77db7` | held | HELD | [{'label': 'Final', 'scores': '2/2/2/3/2 = 2.2'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2 = 2.8'}] |
| [82001682](82001682/README.md) | Gay, Alpheus, House | Manchester | `0267485d-2db0-4a46-82e4-c399e20a0435` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/4/4 = 3.60'}] |
| [82001683](82001683/README.md) | Meetinghouse, The | Hollis | `01738ab9-9c66-40bd-8708-8d842e752bf9` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/3/4/3 = 3.6'}] |
| [82001684](82001684/README.md) | Milford Cotton and Woolen Manufacturing Company | Milford | `57bab3e4-f9b9-4558-8e75-96b3d2e8f166` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/3/3 = 3.60'}] |
| [82001685](82001685/README.md) | Varney School | Manchester | `e9363125-aca5-4416-a965-e94f5e1814d0` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/4/3/4/3 = 3.4'}] |
| [82001687](82001687/README.md) | Wilton Public and Gregg Free Library | Wilton | `4761dcbf-99da-4e3d-9d3b-388254a41857` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/4 = 4.00'}] |
| [82004993](82004993/README.md) | New Hampshire State Union Armory | Manchester | `7ddf11a4-57b6-4f38-a990-7c21d3228f78` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/3/4/3 = 3.6'}] |
| [83001141](83001141/README.md) | Hills House | Hudson | `b7185aa8-cf5c-40b1-9f82-f444a00d459f` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/4/3/3 = 3.2'}] |
| [83001143](83001143/README.md) | Whittaker, Caleb, Place | Weare | `d623778b-3c64-4782-a5e7-6e8f988ca23d` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/3/4/3 = 3.6'}] |
| [83004090](83004090/README.md) | Greenfield Meeting House | Greenfield | `da3beadf-b856-4dde-b5d1-7c19c5a37e4e` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/5 = 4.20'}] |
| [84000530](84000530/README.md) | Bedford Town Hall | Bedford | `17db0291-3d81-49a9-ab2a-b94ccf9639b0` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/4 = 4.00'}] |
| [84000555](84000555/README.md) | New Ipswich Town Hall | New Ipswich | `1917aa8a-d302-411e-92f3-ae7eb6291e5d` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/5 = 4.00'}] |
| [84002812](84002812/README.md) | Hills Memorial Library | Hudson | `a92cfcc4-46c8-4730-ae7b-d76c0d5cf474` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/4/3 = 3.2'}] |
| [85001194](85001194/README.md) | Birchwood Inn | Temple | `613a5f1c-c003-4bd4-9425-270f49e1c04c` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/3 = 3.2'}, {'label': 'Re-Judge', 'scores': '3/4/4/4/3 = 3.6'}] |
| [85001196](85001196/README.md) | Hillsborough County Courthouse | Nashua | `e370a326-22cc-4b9a-b523-62c26452e5cf` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/4 = 3.8'}] |
| [85002192](85002192/README.md) | St. George's School and Convent | Manchester | `176a769e-a405-4320-90ca-ca2fd1cad34e` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/4 = 3.6'}] |
| [85002776](85002776/README.md) | Kimball Brothers Shoe Factory | Manchester | `2614e814-b66c-4115-adfc-dc5bc37b6d3c` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.6'}] |
| [85002777](85002777/README.md) | Hoyt Shoe Factory | Manchester | `b0accf56-0fb9-405f-bd93-e2cabf2c26d6` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/4 = 4.0'}] |
| [85003033](85003033/README.md) | Hill--Lassonde House | Manchester | `67f8e696-cadd-4859-bd26-bca1d5a8adea` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.0'}, {'label': 'Re-Judge', 'scores': '4/3/3/4/3 = 3.4'}] |
| [85003034](85003034/README.md) | Weare Town House | Weare | `48844ccb-ec32-41f7-a739-678822da7b72` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/4 = 4.0'}] |
| [86003364](86003364/README.md) | Old Post Office Block | Manchester | `14bebb19-d914-4dd3-8e36-a926c2d4862a` | held | HELD | [{'label': 'Final', 'scores': '4/4/4/4/3 = 3.8'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/3 = 3.80'}] |
| [86003367](86003367/README.md) | Harrington--Smith Block | Manchester | `e1cb0b71-6932-4a07-bb54-d96267a46ff0` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/4 = 3.8'}] |
| [87002068](87002068/README.md) | Straw, William Parker, House | Manchester | `95ad7f6f-5ca1-4a58-9d1a-e24e3c11bd41` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.2'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/3 = 3.80'}] |
| [88000177](88000177/README.md) | Hubbard, Thomas Russell, House | Manchester | `e59f2492-08b9-4a23-8a90-41ec4d1b643f` | finished | PASS | [{'label': 'Final', 'scores': '3/3/4/3/3 = 3.2'}, {'label': 'Re-Judge', 'scores': '4/4/4/3/3 = 3.60'}] |
| [88001436](88001436/README.md) | Milford Town House and Library Annex | Milford | `51c47e25-0f55-49d3-9977-c217d91102af` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/4 = 4.0'}] |
| [89002056](89002056/README.md) | Killicut--Way House | Nashua | `59749349-0e05-4136-9c7d-ea4cb01d4155` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/3/4/3 = 3.60'}] |
| [89002058](89002058/README.md) | McClure--Hilton House | Merrimack | `ae54e333-0598-4d9c-a63c-18e8b72b889b` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
| [90001350](90001350/README.md) | Grasmere Schoolhouse | Goffstown | `f9f61632-9c75-4b92-aa5c-0db35addaf07` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/4 = 3.80'}] |
| [92000155](92000155/README.md) | Chase, Amos, House and Mill | Weare | `82b55c80-e825-43a8-a068-96a328d1cb67` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/4/3 = 3.60'}] |
| [94000168](94000168/README.md) | Carpenter, Frank Pierce, House | Manchester | `78283fc3-5ad5-4c8a-84e0-6fe36e67d177` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/3/4/3/3 = 3.40'}] |
| [95001426](95001426/README.md) | Goffstown Public Library | Goffstown | `a407faed-fdb2-4dfa-8ae5-8655abb24e8c` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/4 = 4.00'}] |
| [96000193](96000193/README.md) | Goffstown Congregational Church | Goffstown | `a8cf3227-fb01-44d9-8b40-e0e1dd8aebb1` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/4 = 4.00'}] |
| [96000194](96000194/README.md) | Peterborough Town House | Peterborough | `25208a81-1cdb-4731-9efb-8cd9f90583f0` | finished | PASS | [{'label': 'Final', 'scores': '3/4/4/4/5 = 4.00'}] |
| [96001467](96001467/README.md) | Building at 418--420 Notre Dame Ave. | Manchester | `bb8e3806-5b01-48f9-8eca-323ecf3a289d` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/3/4/3/3 = 3.40'}] |
| [97001524](97001524/README.md) | Goffstown High School | Goffstown | `8f38e2f8-0a21-4513-8c76-11944a33f0c5` | finished | PASS | [{'label': 'Final', 'scores': '3/2/3/4/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/4/3/4/4 = 3.80'}] |
| [99000667](99000667/README.md) | Francestown Meetinghouse | Francestown | `168acdef-7681-4a0c-bd5c-156b625ce089` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/3/3 = 3.60'}] |
| [99001482](99001482/README.md) | Citizens' Hall | Lyndeborough | `10e7fc9b-f069-496d-8589-1b9a57c07a1b` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/5 = 4.20'}] |

## Census refs without a sculpt script yet

- 01000204 Hollis Village Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 04000964 Valley Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 06000505 Stark Park — status unmatched, held: site: tier S, never forced into a building footprint
- 07000153 Goffstown Main Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100001321 Milford Suspension Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 10000185 Bennington Village Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100004416 Sainte Marie Roman Catholic Church Parish Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 15000919 Nashua Gummed and Coated Paper Company Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 16000143 Francestown Town Hall and Academy and Town Common Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000026 MacDowell Colony — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 75000124 Contoocook Mills Industrial District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 75000125 Goffstown Covered Railroad Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 75000126 Hillsborough Railroad Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 78000214 Signer's House and Matthew Thornton Cemetery — status unmatched, held: tier B (tranche-notes hillsborough-2): no defensible footprint; nearest candidate 93.3m score 25 (527.7m2, named Brown & Brown of NH), next 211.3m, no convergence for Signer's House, S of Merrimack on US 3
- 78000215 Smyth Tower — status unmatched, held: tier B (tranche-notes hillsborough-2): no defensible footprint; nearest candidates 31.3m score 8.7 (355.5m2) / 34.3m score 5.7 / 35.3m score 4.7, no name/size convergence for Smyth Tower, 718 Smyth Rd
- 79000200 Peabody, William, House — status unmatched, held: tier B (tranche-notes hillsborough-3): no defensible footprint; polygon-overlap candidates 65.2-130.0m score 30, none identifiable as William Peabody House, N. River Rd
- 80000413 Old County Road South Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 81000070 County Farm Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 81000071 Hancock--Greenfield Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 81000072 Lamson Farm — status unmatched, held: tier C (tranche-notes hillsborough-3): no candidate footprint within 300m of NRHP point for Lamson Farm, Lamson Rd
- 82000618 District A — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82000619 District B — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82000620 District C — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82000621 District D — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82000622 District E — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82001679 Amherst Village Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82001686 Whiting, Oliver, Homestead — status unmatched, held: tier B (tranche-notes hillsborough-4): no defensible footprint; nearest polygon-overlap candidate 132.1m score 30, others 171.0m+, no convergence for Oliver Whiting Homestead, Old County Farm Rd
- 83001142 Stonyfield Farm — status unmatched, held: tier B (tranche-notes hillsborough-4): no defensible footprint; nearest candidates 282.6m score 0 / 298.0m / 361.2m, no convergence for Stonyfield Farm, Foster Rd
- 84000525 Flint Estate, The — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84000574 Nashville Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84002813 Kennedy Hill Farm — status unmatched, held: tier C (tranche-notes hillsborough-5): no defensible footprint; nearest candidates 201.3m+ score 0, no convergence for Kennedy Hill Farm, Kennedy Hill Rd
- 84002814 Lyndeborough Center Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85003530 Contoocook Mills Industrial District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86000277 Sanders, G. O., House — status unmatched, held: tier B (tranche-notes hillsborough-6): no defensible footprint; nearest candidate 28.9m score 11.1 named Title Cash (138.8m2), next 33.8m score 6.2, no convergence for G. O. Sanders House, 10 Derry St
- 86002253 US Post Office--Peterborough Main — status unmatched, held: tier C (tranche-notes hillsborough-6): no defensible footprint; nearest candidates 147.9m+ score 0, no convergence for US Post Office--Peterborough Main, 23 Grove St
- 87001460 Nashua Manufacturing Company Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88000178 Hancock Village Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 91001173 New Ipswich Center Village Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 95001051 North Weare Schoolhouse — status unmatched, held: tier B (tranche-notes hillsborough-7): no defensible footprint; nearest candidate 35.2m score 4.8 (250.2m2), next 224.9m+, no convergence for North Weare Schoolhouse, Old Concord Stage Rd
- 96000615 Victory Park Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
