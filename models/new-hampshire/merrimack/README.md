# Merrimack County, New-Hampshire — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-hampshire-merrimack-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 87 · sculpt scripts: 46 · packages built: 46 · package failures: 0 · census refs without sculpt: 41
- Index counts: `{"entries": 87, "finished": 32, "held": 14, "queued": 0, "unmatched": 41, "publishableRefs": 32}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00001038](00001038/README.md) | Robie's Country Store | Hooksett | `817f950d-6391-475d-bd2b-799433bb6888` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
| [00001463](00001463/README.md) | Durgin, Gershom, House | Andover | `80464e2c-7296-4da8-b5d1-990430cf4b1a` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/3 = 3.80'}] |
| [02000640](02000640/README.md) | Hall, Charles S., House | Epsom | `4da9c1ce-4cf4-4fdc-aff4-5027d274a555` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/3 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/4/3/3 = 3.20'}] |
| [02000960](02000960/README.md) | Bennett Farm | Henniker | `a4354f56-74a3-4b82-a32b-85ad27309160` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
| [04001327](04001327/README.md) | Allenstown Meeting House | Allenstown | `71610d58-8894-4b8a-89f9-905685a13780` | finished | PASS | [{'label': 'Final', 'scores': '4/5/4/4/3 = 4.00'}] |
| [05000970](05000970/README.md) | Stanley Tavern | Hopkinton | `8d013502-b0cc-493b-9d57-e9665419b723` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/3 = 3.80'}] |
| [05001444](05001444/README.md) | Bridges, H. Styles, House | Concord | `13ebf0bd-8dc2-4f44-8c15-466fe11c67e8` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/4/3/3/2 = 3.00'}] |
| [06000131](06000131/README.md) | Contoocook Railroad Depot | Hopkinton | `ea971d3c-390c-4962-868f-2826c3fbb7eb` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/4 = 4.00'}] |
| [07000154](07000154/README.md) | Rolfe Barn | Concord | `24491f92-29a8-42af-b35f-011e57ef387d` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/4 = 3.80'}] |
| [07000155](07000155/README.md) | Dimond Hill Farm | Concord | `57951f59-2bbd-49f7-98ff-a08316a78fd6` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/3/3 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [13000384](13000384/README.md) | Bradford Center Meetinghouse | Bradford | `06c5fc80-9890-4358-9ae1-792d246590ab` | finished | PASS | [{'label': 'Final', 'scores': '3/3/2/4/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/3/4/4/3 = 3.60'}] |
| [73000269](73000269/README.md) | Old Post Office | Concord | `d548e646-6f5a-4bcb-baf6-9be2781e9e9d` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/4/3 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/4/3 = 3.20'}] |
| [74000196](74000196/README.md) | Webster, Daniel, Family Home | West Franklin | `be1589f6-6502-45fe-adc7-da45ae00e6fd` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/4 = 3.60'}] |
| [75000235](75000235/README.md) | Salisbury Academy Building | Salisbury | `8482e250-4708-421f-8b1d-e9486701f607` | finished | PASS | [{'label': 'Final', 'scores': '2/3/3/4/2 = 2.80'}, {'label': 'Re-Judge', 'scores': '4/3/4/4/3 = 3.60'}] |
| [77000092](77000092/README.md) | Long, William H., Memorial | Hopkinton | `ee38db0f-a1e0-4ef7-9798-66ef83fda991` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/3/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/4/4/3/3 = 3.60'}] |
| [78000216](78000216/README.md) | Eagle Hotel | Concord | `d3f81250-43d9-4cbe-ac8e-a29c204757df` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/4 = 3.60'}] |
| [78000217](78000217/README.md) | Hall Memorial Library | Northfield | `e969a043-b396-43c1-8000-6d74eeb2a197` | held | HELD | [{'label': 'Final', 'scores': '2/3/3/4/2 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/4/2 = 3.00'}] |
| [79000201](79000201/README.md) | Center Meetinghouse | Newbury | `962a0d76-25e1-466c-889a-1aa27c52971c` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
| [79000202](79000202/README.md) | Merrimack County Courthouse | Concord | `45d49942-ad87-43c5-bf2c-f201e069da91` | held | HELD | [{'label': 'Final', 'scores': '2/3/2/3/2 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/4/3/3/2 = 3.00'}] |
| [79000318](79000318/README.md) | Pierce, Franklin, House | Concord | `0f42dc9e-ece9-485e-a3ee-39a2f87bddb5` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/4/3 = 3.60'}] |
| [80000293](80000293/README.md) | Bradford Town Hall | Bradford | `9ef575ce-0148-4b3c-9961-ea356f2e8313` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/4 = 4.00'}] |
| [80000295](80000295/README.md) | Howe--Quimby House | Hopkinton | `a01b484b-1f0c-47b7-9cb6-964fd77b93f2` | held | HELD | [{'label': 'Final', 'scores': '4/4/3/4/2 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/2 = 3.60'}] |
| [80000415](80000415/README.md) | Merrimack County Bank | Concord | `df18ad07-81b2-49a5-ac1c-a5cefcd57271` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/3 = 3.80'}] |
| [80000418](80000418/README.md) | Upham--Walker House | Concord | `628ba7ca-ffc5-4c5f-b570-2dd2a3da7162` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/3/4 = 3.80'}] |
| [81000073](81000073/README.md) | Boscawen Public Library | Boscawen | `d8046a4f-77f4-4361-af87-e114437f52b4` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/4 = 3.80'}] |
| [81000074](81000074/README.md) | Henniker Town Hall | Henniker | `f1b23fea-bfc3-4aa2-b794-fe15dcdba03c` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/4 = 3.80'}] |
| [81000075](81000075/README.md) | White Farm | Concord | `c39bb7ff-2e84-4df4-81b2-dbf180628420` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/3/2 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2 = 2.80'}] |
| [82001688](82001688/README.md) | Chamberlin House | Concord | `384c40b3-c213-4b97-b4fa-1b02a76bb873` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/4/4/3/3 = 3.60'}] |
| [82001689](82001689/README.md) | First Congregational Church of Boscawen | Boscawen | `455a9eca-d345-4f6d-a27a-d6a0a5ce3f0c` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/3/3 = 3.60'}] |
| [82001690](82001690/README.md) | Foster, Reuben, House and Cleaves, Perley, House | Concord | `1ed6f751-2f78-47b0-8a36-182952e3e873` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/4/4 = 3.80'}] |
| [82001858](82001858/README.md) | Farrington House | Concord | `68a97481-c2f2-4f31-8823-3f7e62fc6329` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
| [83004204](83004204/README.md) | Crippen, Henry J., House | Concord | `e7004e10-50a8-442f-a242-dc58c36396e5` | finished | PASS | [{'label': 'Final', 'scores': '2/3/2/4/4 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/4 = 4.00'}] |
| [84000500](84000500/README.md) | 2 1/2 Beacon Street | Concord | `951c94f1-5fda-402a-84d8-7ebe4de510b5` | finished | PASS | [{'label': 'Final', 'scores': '4/2/3/4/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/4/3/4/3 = 3.60'}] |
| [85000479](85000479/README.md) | Old Webster Meeting House | Webster | `903afbcf-88ee-4ca7-8fe0-5ac699fa7b47` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/4 = 3.60'}] |
| [85000480](85000480/README.md) | Webster Congregational Church | Webster | `c4efb5bd-3745-4ddd-aaab-0487911631ff` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
| [85001191](85001191/README.md) | South Danbury Christian Church | Danbury | `ace73016-81bc-4544-aa25-bd014f949af7` | held | HELD | [{'label': 'Final', 'scores': '2/3/2/4/2 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/3/3/4/2 = 3.00'}] |
| [85002187](85002187/README.md) | Whipple, Dr. Solomon M., House | New London | `8cce93e7-f6b1-4a61-a70a-ea4e62816452` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/4/4/2 = 3.20'}] |
| [85002781](85002781/README.md) | Millville School | Concord | `93cc8094-22f0-49d6-bcfb-ec2f48274430` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/3/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/3/4/4 = 3.80'}] |
| [86000278](86000278/README.md) | Noyes, Jacob, Block | Suncook | `8bec239d-6036-4098-9bd6-afa45980cf63` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/4/3/3/3 = 3.20'}] |
| [87000818](87000818/README.md) | Endicott Hotel | Concord | `05ee58b6-b303-4cff-bb68-955ba616c3cc` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/2/4 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/4/3/4 = 3.40'}] |
| [87001425](87001425/README.md) | Downing, Lewis, Jr., House | Concord | `2e2be624-fcfe-4ed9-9058-466658aed4b4` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/3/4/3/3 = 3.40'}] |
| [88000658](88000658/README.md) | New Hampshire Savings Bank Building | Concord | `00ebc59a-0ebe-4724-82e6-f61185c1141d` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/3/5 = 3.80'}] |
| [89000450](89000450/README.md) | Lower Warner Meetinghouse | Lower Warner | `dd35d0e6-2c4d-4363-a6a5-8a1812971a0e` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/4 = 3.80'}] |
| [90001351](90001351/README.md) | Loudon Town Hall | Loudon | `053c40e0-6be1-44cb-b95d-c701f8129fd0` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/3/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/4/4/3/3 = 3.60'}] |
| [92001082](92001082/README.md) | Harvey, Matthew, House | Sutton | `55e6fab8-2a09-43d3-ae1d-1c2971a42cde` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/4/3/3/2 = 3.20'}] |
| [93000147](93000147/README.md) | Pillsbury Memorial Hall | Sutton | `6804edf2-3e57-47ee-953b-69b5b0b260ab` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/3/4 = 3.60'}] |

## Census refs without a sculpt script yet

- 00000652 Downtown Concord Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 00001288 Hay Estate — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 02000641 Page Belting Company Mills — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 03000926 Waterloo Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 04000149 Pineground Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 05000174 Suncook Village Commercial--Civic Historic Distrct — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 05001446 Baptist New Meeting House — status unmatched, held: tier B recorded (tranche-notes merrimack-0, no tier stated): no defensible footprint forced for Baptist New Meeting House, 461 Main St; nearest candidates 12.3m score 27.7 (158.0m2) / 15.3m score 24.7, no convergence recorded
- 08000512 Hersey Farms Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 08001031 Old North Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 100001962 Concord Gas Light Company, Oil Tank Storage Building — status unmatched, held: structure: tier S, never forced into a building footprint
- 10000891 Blossom Hill and Calvary Cemeteries — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 75000129 Canterbury Shaker Village — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 75000130 Sulphite Railroad Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 75000234 Concord Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 76000128 Bement Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 76000129 Rowell's Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 76000130 Waterloo Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 76000221 Dalton Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 80000292 Boscawen Academy and Much-I-Do-Hose House — status unmatched, held: tier B recorded (tranche-notes merrimack-2, >50m, no tier stated): nearest candidates 111.3m score 0 (245.8m2) / 112.8m score 0, no convergence for Boscawen Academy and Much-I-Do-Hose House, King St
- 80000294 Hopkinton Railroad Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 80000296 Memorial Arch of Tilton — status unmatched, held: structure: tier S, never forced into a building footprint
- 80000416 Pittsfield Center Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82000623 White Park — status unmatched, held: site: tier S, never forced into a building footprint
- 82001691 Franklin Falls Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82001692 Leavitt Farm — status unmatched, held: tier B recorded (tranche-notes merrimack-3, no tier stated): nearest candidates 107.2-121.6m score 30, no convergence for Leavitt Farm, 103 Old Loudon Rd
- 83004203 Concord Civic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84003216 Morrill--Lassonde House — status unmatched, held: tier B recorded (tranche-notes merrimack-3, no tier stated): nearest candidate 30.9m score 9.1 (81.8m2), next 206.4m+, no convergence for Morrill--Lassonde House, E of King St
- 84003219 Northfield Union Church — status unmatched, held: tier B recorded (tranche-notes merrimack-3, no tier stated): no candidate footprint within 300m of NRHP point for Northfield Union Church, Sondogardy Pond Rd
- 84003222 Pleasant View Home — status unmatched, held: tier B recorded (tranche-notes merrimack-3, no tier stated): nearest candidates 152.5-218.8m score 30, no convergence for Pleasant View Home, 227 Pleasant St
- 84003225 Rollins, Gov. Frank West, House — status unmatched, held: tier B recorded (tranche-notes merrimack-3, no tier stated): no defensible footprint forced for Rollins, Gov. Frank West, House, 135 N. State St; nearest candidates 9.9m score 30.1 (70.8m2) / 16.5m score 23.5, no convergence recorded
- 85002186 Hill Center Church — status unmatched, held: tier B (tranche-notes merrimack-4): nearest candidate 122.3m score 25 (517.2m2, Hill Town Offices), next 284.1m+, no convergence for Hill Center Church, Hill Center Rd
- 85002188 Pembroke Mill — status unmatched, held: tier B (tranche-notes merrimack-4): nearest candidate 37.9m score 2.1 (84.2m2), next 252.4m+, no convergence for Pembroke Mill, 100 Main St
- 88000179 Murray Hill Summer Home District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 89000186 North Wilmot Union Meetinghouse — status unmatched, held: tier C (tranche-notes merrimack-5): nearest candidates 178.9m score 0 (135.0m2) / 181.8m+, no convergence for North Wilmot Union Meetinghouse
- 89000189 Potter Place Railroad Station — status unmatched, held: tier C (tranche-notes merrimack-5): nearest candidate 206.2m score 41 (195.1m2, Potter Place Depot), next 258.9m+, no defensible footprint forced for Potter Place Railroad Station, Depot St
- 89000190 Keniston Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 89000191 East Andover Village Center Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 89000192 Bog Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 92000632 Bear Brook State Park Civilian Conservation Corps (CCC) Camp Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 93000462 South Sutton Meeting House — status unmatched, held: tier B (tranche-notes merrimack-5): nearest candidates 30.7m score 9.3 (67.9m2) / 31.5m score 8.5, no convergence for South Sutton Meeting House, 17 Meeting House Hill Rd
- 95001052 Tuttle, Donald D., House — status unmatched, held: tier C (tranche-notes merrimack-5): nearest candidates 99.0m score 0 (2181.7m2) / 216.9m score 0, no convergence for Tuttle, Donald D., House, 257 Pleasant St
