# Sullivan County, New-Hampshire — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-hampshire-sullivan-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 68 · sculpt scripts: 39 · packages built: 39 · package failures: 0 · census refs without sculpt: 29
- Index counts: `{"entries": 68, "finished": 28, "held": 11, "queued": 0, "unmatched": 29, "publishableRefs": 28}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000205](01000205/README.md) | Blow-Me-Down Grange | Plainfield | `dbcd3e27-b6d5-422a-b4ea-20ad4e73343d` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/3/4/3 = 3.60'}] |
| [100000468](100000468/README.md) | Richards, Dexter, & Sons Woolen Mill | Newport | `f618b287-e036-4fe5-beab-2ad2da24a093` | held | HELD | [{'label': 'Final', 'scores': '2/3/3/4/1 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/3/3/4/1 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/4/3/4/1 = 3.00'}] |
| [100004859](100004859/README.md) | Langdon Meeting House | Langdon | `504804f9-d289-48db-b4a1-8cdab023fa65` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
| [72000111](72000111/README.md) | St. Gaudens, Louis, House and Studio | Cornish | `f420b245-718c-4337-a63c-c46f8938b599` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/3/3/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/3/3/4/3 = 3.40'}] |
| [73000176](73000176/README.md) | Claremont City Hall | Claremont | `ee4629c9-7664-496a-ae69-3ee855437cbd` | held | HELD | [{'label': 'Final', 'scores': '2/3/3/3/2 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/4/3/3/2 = 3.00'}] |
| [73000178](73000178/README.md) | Sullivan County Courthouse | Newport | `ab7f5d08-8a2b-46ff-aa86-aa89de38a6a1` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/2 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/3/4/4/3 = 3.60'}] |
| [75000132](75000132/README.md) | Acworth Congregational Church | Acworth | `657302d8-dccd-4c71-b415-789f8c74fd3d` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/4/3 = 3.60'}] |
| [75000133](75000133/README.md) | Chase, Salmon P., Birthplace | Cornish Flat | `5fe53ebe-1d0d-40e5-8915-21d0aa012c50` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/3/3/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/3/4/4/3 = 3.60'}] |
| [77000164](77000164/README.md) | Nettleton House | Newport | `3cd59209-6fa5-4055-9ad8-070e5393731b` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
| [78000222](78000222/README.md) | First Baptist Church of Cornish | Cornish Flat | `a4332ae7-9a5c-4a56-9f76-b02325f976f4` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/3 = 3.80'}] |
| [78000337](78000337/README.md) | Reed, Isaac, House | Newport | `b282df49-4c4c-458e-9c7c-6137be074bee` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/4/3/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/4/3/2 = 3.00'}] |
| [78000419](78000419/README.md) | Trinity Church | Cornish Mills | `d3d696d6-687f-4d15-8500-d115d465cea8` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/4/3/4/3 = 3.60'}] |
| [79000213](79000213/README.md) | Dexter, David, House | Claremont | `65fdd198-dac3-4609-8815-398d80a8f6e3` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
| [79000214](79000214/README.md) | Gunnison, Capt. John, House | Goshen | `444e5972-f0b6-4f49-8075-59ff24cd05ab` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/2 = 3.60'}, {'label': 'Re-Judge', 'scores': '3/4/4/4/3 = 3.60'}] |
| [79000215](79000215/README.md) | Rossiter, William, House | Claremont | `b9771f8d-0840-43ec-9842-0019bf8d175d` | finished | PASS | [{'label': 'Final', 'scores': '3/3/4/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/3/4/4/3 = 3.60'}] |
| [79000320](79000320/README.md) | Claremont Warehouse No. 34 | Claremont | `0b3c7d77-facd-421c-a81e-4d678f68fda0` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/4/3 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/3/4/4/3 = 3.40'}] |
| [80000318](80000318/README.md) | English Church | Claremont | `1f5a7a62-e6f3-4421-81d3-5b8f5a8f0b79` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/4 = 4.00'}] |
| [80000319](80000319/README.md) | Lempster Meetinghouse | Lempster | `6ae0769d-6362-4b06-830c-b122d7406569` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/3 = 3.80'}] |
| [80000320](80000320/README.md) | Little Red School House 1835 District No. 7 | Newport | `db7d0478-9c38-4ed1-a87c-d96864b5767c` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/3 = 3.80'}] |
| [80000322](80000322/README.md) | Protectworth Tavern | Springfield | `e7f5a729-2347-405b-a164-df7fd2e15a4f` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/3/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/4/4/4/3 = 3.60'}] |
| [80000383](80000383/README.md) | Town Hall and Courthouse | Newport | `cc397e97-8417-4746-a58d-8a11fba57270` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '2/3/4/4/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/4/4/4/2 = 3.40'}] |
| [82001697](82001697/README.md) | Mothers' and Daughters' Club House | Plainfield | `a83aed93-987a-4bd6-9e6f-99d296b0a4d8` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/4 = 3.80'}] |
| [83004206](83004206/README.md) | Acworth Silsby Library | Acworth | `3fb8d484-2d9f-4230-8218-99602cfcbee0` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/4/4 = 3.80'}] |
| [85001200](85001200/README.md) | Plainfield Town Hall | Plainfield | `4721ae7d-ad00-4b64-bdb7-28acef0d1821` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/3/4/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '3/3/4/4/3 = 3.40'}] |
| [85001308](85001308/README.md) | Backside Inn | Goshen | `2dc1280d-bf47-42ee-aab8-8276900f3294` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/4/4/4/3 = 3.60'}] |
| [85001309](85001309/README.md) | Burford House | Goshen | `fa0d8e7e-011e-4e04-ab4a-c715777494ea` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/4/4/3/3 = 3.60'}] |
| [85001310](85001310/README.md) | Cote House | Goshen | `8d7462aa-a9bd-4732-94ca-045fce756a7a` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/2 = 2.60'}, {'label': 'Re-Judge', 'scores': '4/3/3/3/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/3/3/3/2 = 3.00'}] |
| [85001311](85001311/README.md) | Covit House | Goshen | `ae1b65f5-a12f-4b75-ad6b-76c470c04017` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/4/3/4/3 = 3.60'}] |
| [85001313](85001313/README.md) | Garber House | Goshen | `620a4ba1-175d-4956-9d7d-520a073ed785` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}, {'label': 'Re-Judge', 'scores': '4/4/3/3/2 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/4/3/4/2 = 3.40'}] |
| [85001314](85001314/README.md) | Giffin House | Goshen | `72f4043f-d22b-4f09-9851-9f9e0e4122c3` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
| [85001318](85001318/README.md) | Pike House | Goshen | `e4170f4a-8ded-4583-9e8b-3093b67e304a` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/4/3/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '3/4/3/4/3 = 3.40'}] |
| [85001319](85001319/README.md) | Purnell House | Goshen | `03ee1f78-5dbe-418c-9fc7-982ec99a9b60` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/3/4/4 = 3.80'}] |
| [85001320](85001320/README.md) | Scranton House | Goshen | `596f7584-0532-47e6-b440-0425dd6806df` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/4/3/4/3 = 3.60'}] |
| [85001323](85001323/README.md) | Welcome Acres | Goshen | `0c5ec19d-9b26-4d21-a9ec-a7fa36dbf7a1` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/3/4/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '3/4/4/4/3 = 3.60'}] |
| [85001324](85001324/README.md) | Williamson House | Goshen | `eea5d86a-cf88-4677-994f-b69caef30b0c` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/4/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '3/4/4/4/3 = 3.60'}] |
| [85001325](85001325/README.md) | Windswept Acres-Powers House | Goshen | `91f9b3d1-3aa5-434f-9708-d61d1ff02c48` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/4/3/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/3/4/3 = 3.60'}] |
| [89000187](89000187/README.md) | South Congregational Church | Newport | `38a32e27-9bce-47a0-9213-6daad100c5e2` | finished | PASS | [{'label': 'Final', 'scores': '3/3/4/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '3/4/4/4/3 = 3.60'}] |
| [90001847](90001847/README.md) | Farwell School | Charlestown | `2df263ba-4bf3-4df9-a980-6fb72721dcf4` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/3/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/4/4/3/2 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/2 = 3.60'}] |
| [98001548](98001548/README.md) | Meriden Town Hall | Plainfield | `161cd7d3-04a1-4275-937a-a052e0a851f3` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/4 = 4.00'}] |

## Census refs without a sculpt script yet

- 05000568 North Charlestown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 06001130 First Universalist Chapel — status unmatched, held: tier B (tranche-notes sullivan-0): nearest candidates 219.6m score 0 (Lempster Town Hall) and 232.9m+, no convergence for First Universalist Chapel, 3 2nd NH Turnpike
- 13000802 Saint-Gaudens National Historic Site Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000120 Saint-Gaudens National Historic Site — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 73000177 Cold River Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 73000179 Prentiss Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 75000134 Pier Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 75000135 Wright's Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 76000135 Cornish--Windsor Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 78000220 Blow-Me-Down Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 78000221 Dingleton Hill Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 78000223 Kenyon Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 78003454 Central Business District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78003455 Lower Village District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79000272 Monadnock Mills — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80000321 Meriden Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 84003252 Charlestown Town Hall — status unmatched, held: tier C (tranche-notes sullivan-2): no candidate footprint within 300m of NRHP point; Charlestown Town Hall footprint absent/not identifiable off Main St
- 84003257 Richards Free Library — status unmatched, held: tier B/C in tranche-notes sullivan-2, recorded B: nearest candidates 28.5m score 11.5 (42.4m2) / 30.1m score 9.9 (97.1m2), no size/name convergence for Richards Free Library, 58 N Main St
- 85001199 Unity Town Hall — status unmatched, held: tier C (tranche-notes sullivan-2): nearest candidates 167.2-195.1m score 0, no defensible Unity Town Hall footprint off Unity Rd
- 85001201 Eagle Block — status unmatched, held: district (tranche-notes sullivan-2): Eagle Block bounded by Depot/Sunapee/Central/West Sts, no single defensible building footprint forced; nearest candidate 10.7m is Salt Hill Pub (245.7m2), contributing buildings not individually matched this run
- 85001312 Durham House — status unmatched, held: tier B (tranche-notes sullivan-3): nearest candidates 41.3m score 0 (249.7m2) / 60.2m score 0, no name/size convergence for Durham House, Ball Park Rd
- 85001315 Janicke House — status unmatched, held: tier C (tranche-notes sullivan-3): nearest candidates 97.5-130.7m score 0, no defensible Janicke House footprint on Goshen Center Rd
- 85001316 Knights-Morey House — status unmatched, held: tier C (tranche-notes sullivan-3): only candidate 109.2m score 0 (318.6m2), no convergence for Knights-Morey House, Province Rd
- 85001317 Lear House — status unmatched, held: tier B (tranche-notes sullivan-3): nearest candidates 110.8m score 30 (88.5m2) / 137.5m score 30, no size/address convergence for Lear House, Province Rd
- 85001321 Seavey House — status unmatched, held: tier B (tranche-notes sullivan-4): nearest candidates 182.6-199.3m score 0, no convergence for Seavey House, NH 10
- 85001322 Stelljes House — status unmatched, held: tier C (tranche-notes sullivan-4): nearest candidates 238.9m score 0 (334.0m2) / 277.3m score 0, no defensible Stelljes House footprint on NH 31
- 86000345 Washington Common Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86001235 Springfield Town Hall and Howard Memorial Methodist Church — status unmatched, held: tier B (tranche-notes sullivan-4): nearest candidates 200.7m score 0 (Springfield Post Office) / 261.4m Libbie Cass Library, no convergence for Springfield Town Hall and Howard Memorial Methodist Church, Four Corners Rd
- 87000835 Charlestown Main Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
