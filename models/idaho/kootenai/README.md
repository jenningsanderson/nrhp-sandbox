# Kootenai County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-kootenai-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 44 · sculpt scripts: 28 · packages built: 28 · package failures: 0 · census refs without sculpt: 16
- Index counts: `{"entries": 44, "finished": 10, "held": 18, "queued": 0, "unmatched": 16, "publishableRefs": 10}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000834](01000834/README.md) | Kootenai County Jail | Rathdrum | `ba7b1233-af17-484e-8108-c376c7ad5b88` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [100007118](100007118/README.md) | Hamilton, Boyd and Alta, House | Coeur d'Alene | `a5da7fa0-acd5-4406-bddb-b4ddf33979ba` | finished | PASS | 3.8 |
| [66000312](66000312/README.md) | Cataldo Mission | Cataldo | `03d6a7d7-8e72-4718-896d-b0e5a0609f54` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3/3.5/4/3.5 = 3.50'}] |
| [74000742](74000742/README.md) | Rathdrum State Bank | Rathdrum | `22135917-279b-4b80-b201-b995fba98093` | finished | PASS | 3.8 |
| [76000676](76000676/README.md) | Roosevelt School | Coeur d'Alene | `070d5b8f-12d9-473b-85b4-18112b465c24` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/4/2.5 = 3.40'}] |
| [77000461](77000461/README.md) | Coeur d'Alene Federal Building | Coeur d'Alene | `604f43d0-de90-4129-adf6-8df9f8c44990` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3/3/4 = 3.40'}, {'label': 'Final', 'scores': '3.5/3.5/3/3.5/4 = 3.50'}] |
| [77000462](77000462/README.md) | Kootenai County Courthouse | Coeur d'Alene | `3393157f-2636-43f6-a30a-60e87be3c32c` | finished | PASS | [{'label': 'Final', 'scores': '3/3.5/3/3.5/3.5 = 3.30'}, {'label': 'Final', 'scores': '3/3.5/3.5/3.5/3.5 = 3.40'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [77000463](77000463/README.md) | St. Thomas Catholic Church | Coeur d'Alene | `ded3c090-4f94-4999-8efa-7fdaadbb77db` | held | HELD | [{'label': 'Final', 'scores': '2.5/3/2.5/3.5/2 = 2.70'}] |
| [77000464](77000464/README.md) | St. Stanislaus Kostka Mission | Rathdrum | `58f5f9fe-9f82-42b2-ae6e-6fb3baef7de6` | finished | PASS | 3.6 |
| [78001070](78001070/README.md) | Clark House | Clarksville | `99e25efc-84b8-4202-87ba-348add910e5d` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3.5/2.5 = 3.00'}] |
| [78001071](78001071/README.md) | Coeur d'Alene Masonic Temple | Coeur d'Alene | `286bba67-5236-452b-9983-ed2191708508` | finished | PASS | [{'label': 'Final', 'scores': '4/2.5/3/3.5/4 = 3.40'}, {'label': 'Final', 'scores': '3.5/2.5/3/3.5/4 = 3.30'}, {'label': 'Final', 'scores': '3.5/3.5/3/3.5/4 = 3.50'}] |
| [79000792](79000792/README.md) | Coeur d'Alene City Hall | Coeur d'Alene | `b06bb57d-190a-4f18-aeb8-e690538dd391` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3/3.5/2.5 = 3.20'}] |
| [79000793](79000793/README.md) | First United Methodist Church | Coeur d'Alene | `ded3c090-4f94-4999-8efa-7fdaadbb77db` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}] |
| [84003851](84003851/README.md) | Post Falls Community United Presbyterian Church | Post Falls | `fd66c287-d05f-4cec-9669-84946e228dba` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/2.5/3.5/4 = 3.40'}, {'label': 'Final', 'scores': '3.5/3.5/3/3.5/4 = 3.50'}] |
| [85001126](85001126/README.md) | Davey, Harvey M., House | Coeur d'Alene | `515e091b-f56c-44d5-b4a9-e63a03f3adcb` | held | HELD | [{'label': 'Final', 'scores': '4/3.5/3.5/4/2.5 = 3.50'}] |
| [85002090](85002090/README.md) | Bayview School II | Bayview | `6968530c-b718-469c-9fe8-5c5083045353` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3/3.5/2.5 = 3.20'}] |
| [85002093](85002093/README.md) | Cedar Mountain School | Athol | `b40f1c55-6d4b-488e-b4c4-3f617203bf6a` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3/2 = 3.10'}] |
| [85002094](85002094/README.md) | Cougar Gulch School III | Post Falls | `6facb8a7-2236-4c95-acbf-505974a5b948` | finished | PASS | 3.8 |
| [85002097](85002097/README.md) | Lane School II | Lane | `45c94629-e6ce-4a1a-8dc1-5c6dd207b944` | held | HELD | [{'label': 'Final', 'scores': '3/3.5/3.5/3/2.5 = 3.10'}] |
| [85002099](85002099/README.md) | Pleasant View School II | Pleasant View | `896fbbd3-22fa-4b01-874f-96461d313d4c` | held | HELD | [{'label': 'Final', 'scores': '3/3/2.5/3.5/2.5 = 2.90'}] |
| [85002100](85002100/README.md) | Prairie School II | Coeur d'Alene | `ee3d3999-8698-4bb5-9dd1-f2e6e6e42e6c` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3/2.5 = 3.20'}] |
| [85002101](85002101/README.md) | Rose Lake School II | Rose Lake | `9ca290bb-8d5c-410a-a4e1-e41f8ee1d5fb` | held | HELD | [{'label': 'Final', 'scores': '3/3.5/3/2.5/2 = 2.80'}] |
| [85002102](85002102/README.md) | Upper Twin Lakes School | Silver Sands Beach | `84298943-4533-464a-a44d-29af14b1cde0` | held | HELD | [{'label': 'Final', 'scores': '3.5/4/3.5/3/2 = 3.20'}] |
| [85002156](85002156/README.md) | Thunborg, Jacob and Cristina, House | Hayden Lake | `a02f38d6-804c-4a68-9d07-0fb8ba134817` | held | HELD | [{'label': 'Final', 'scores': '3/2.5/2.5/3.5/2 = 2.70'}] |
| [87001562](87001562/README.md) | Finch, John A., Caretakers House | Hayden Lake | `8a214df4-d4bd-4c51-b6d1-cd093f714ce3` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3/3.5/2.5 = 3.20'}] |
| [88000272](88000272/README.md) | Gray, John P. and Stella, House | Coeur d'Alene | `e6cec4d1-9fef-4beb-984b-454dea242df0` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3/3.5/2 = 3.00'}] |
| [97000765](97000765/README.md) | Young, Samuel and Ann, House | Post Falls | `2c3a5070-3eac-4e18-a4ef-282454ed9e46` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3/3.5 = 3.40'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [99001476](99001476/README.md) | Crane, Silas W., and Elizabeth, House | Harrison | `db8ffeab-90fa-44eb-9e2c-202801d4d57d` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3/3.5/2.5 = 3.20'}] |

## Census refs without a sculpt script yet

- 03000124 Spokane Valley Land and Water Company Canal — status unmatched, held: structure: tier S, never forced into a building footprint
- 09001163 Mooney-Dahlberg Farmstead — status unmatched, held: no defensible footprint: nearest candidate 460.6m score 0.0
- 100010923 Coeur d'Alene Garden District Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 75000633 Inland Empire Electric Railway Substation — status unmatched, held: no defensible footprint: nearest candidate 455.1m score 0.0
- 79000794 Fort Sherman Buildings — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79000795 Spirit Lake Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85002091 Bellgrove School II — status unmatched, held: no defensible footprint: nearest candidate 402.1m score 0.0
- 85002092 Cave Lake School — status unmatched, held: no candidate footprint within 300m of NRHP point
- 85002095 East Hayden Lake School II — status unmatched, held: no defensible footprint: nearest candidate 32.2m score 7.8
- 85002096 Indian Springs School II — status unmatched, held: no candidate footprint within 300m of NRHP point
- 85002098 McGuires School — status unmatched, held: no defensible footprint: nearest candidate 10.5m score 29.5
- 90000548 Mullan Road — status unmatched, held: site: tier S, never forced into a building footprint
- 92000418 Sherman Park Addition — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92000420 Treaty Rock — status unmatched, held: site: tier S, never forced into a building footprint
- 96001505 Harrison Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 96001507 Washington Water Power Bridges — status unmatched, held: structure: tier S, never forced into a building footprint
