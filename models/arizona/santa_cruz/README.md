# Santa Cruz County, Arizona — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `arizona-santa_cruz-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 50 · sculpt scripts: 32 · packages built: 32 · package failures: 0 · census refs without sculpt: 18
- Index counts: `{"entries": 50, "finished": 12, "held": 20, "queued": 0, "unmatched": 18, "publishableRefs": 12}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [14000244](14000244/README.md) | U.S. Inspection Office, Morley Gate-Nogales, Arizona | Nogales | `3afb20eb-3f2b-415c-aee2-1e654a8bce86` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/4/2 = 3.40'}] |
| [70000115](70000115/README.md) | Old Tubac Schoolhouse | Tubac | `6169d5ae-0cb1-4d8c-b9a9-6332b60c1d4a` | finished | PASS | 3.6 |
| [75000360](75000360/README.md) | Kitchen, Pete, Ranch | Nogales | `2483f242-6274-425b-ab7c-e203e8d7a102` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [77000239](77000239/README.md) | Santa Cruz County Courthouse | Nogales | `f6bc6d64-8fda-4a96-b109-6d215ab1b788` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/3 = 3.20'}] |
| [80000772](80000772/README.md) | Old Nogales City Hall and Fire Station | Nogales | `80d86a68-31b9-4648-93f4-b0f42400dc53` | held | PASS | [{'label': 'Final', 'scores': '4/4/4/3/3 = 3.60'}] |
| [85001848](85001848/README.md) | Burton Building | Nogales | `0f5e3d23-7ee5-44a1-94f3-5a4bc8f71c9a` | held | HELD | [{'label': 'Final', 'scores': '4/4/3/3/2 = 3.20'}] |
| [85001849](85001849/README.md) | Cranz, Frank F., House | Nogales | `0305e98f-862a-4f6b-aed3-97e474b1c969` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/3 = 3.20'}] |
| [85001850](85001850/README.md) | Bowman, W. G., House | Nogales | `41bf6ebc-a9ca-4ad7-8585-976860b65a48` | held | HELD | [{'label': 'Final', 'scores': '4/4/3/4/2 = 3.40'}] |
| [85001851](85001851/README.md) | Arizona-Sonora Manufacturing Company Machine Shop | Nogales | `5dd1c43c-5d54-4e77-9fe3-e036c3dbf1e2` | finished | PASS | 3.6 |
| [85001852](85001852/README.md) | Bowman Hotel | Nogales | `0f5e3d23-7ee5-44a1-94f3-5a4bc8f71c9a` | held | HELD | [{'label': 'Final', 'scores': '4/4/3/3/2 = 3.20'}] |
| [85001853](85001853/README.md) | Dunbar, George, House | Nogales | `e3aa2457-153e-4b22-a0bb-89609518d8bd` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/3/3 = 3.40'}] |
| [85001854](85001854/README.md) | Harrison, Sen. James A., House | Nogales | `fd499b06-40f3-4b3f-abc8-fefb34412b6d` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/3 = 3.20'}] |
| [85001855](85001855/README.md) | Marsh, George B., Building | Nogales | `d8b6de9c-81be-477e-9bd8-f6c8a2195f3c` | held | HELD | [{'label': 'Final', 'scores': '4/4/3/3/2 = 3.20'}] |
| [85001856](85001856/README.md) | House at 220 Walnut Street | Nogales | `6249d17f-6aa9-44bc-b4cb-9fb5c9b4729e` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/3/2 = 3.20'}] |
| [85001857](85001857/README.md) | House at 334--338 Walnut Street | Nogales | `580b82aa-bfc7-46f8-98dc-7142756d59f2` | finished | PASS | 3.8 |
| [85001858](85001858/README.md) | House at 665 Morley Avenue | Nogales | `62a2a086-43f9-4e07-b0ac-3e486eec6661` | held | HELD | [{'label': 'Final', 'scores': '4/4/3/3/3 = 3.40'}] |
| [85001859](85001859/README.md) | Kress, S. H., & Co., Building | Nogales | `7f032724-fa7c-4d53-9671-005808c91b8c` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/3/3 = 3.40'}] |
| [85001860](85001860/README.md) | Las Dos Naciones Cigar Factory | Nogales | `a3e51db2-11a3-435b-a33f-077c3a8721d2` | held | HELD | [{'label': 'Final', 'scores': '3/4/4/3/2 = 3.20'}] |
| [85001861](85001861/README.md) | Hotel Blanca | Nogales | `d9806455-96f3-49df-921b-a41ef6186f98` | held | HELD | [{'label': 'Final', 'scores': '4/4/4/3/2 = 3.40'}] |
| [85001862](85001862/README.md) | Mediterranean Style House | Nogales | `b74fbd30-902d-46de-8245-4ff26ec2708c` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/3/4 = 3.60'}] |
| [85001863](85001863/README.md) | Mediterranean Style House | Nogales | `827b0616-5425-45f8-b2e9-163ce2a52c5c` | finished | PASS | [{'label': 'Final', 'scores': '3/4/4/4/3 = 3.60'}] |
| [85001864](85001864/README.md) | Miller, Hugo, House | Nogales | `e04e630f-ea25-4163-8f6e-e38545a0bf99` | held | PASS | [{'label': 'Final', 'scores': '4/4/4/3/3 = 3.60'}] |
| [85001866](85001866/README.md) | Nogales High School | Nogales | `94a162c2-93ad-4f1d-94d2-0b03995a2867` | finished | PASS | 3.8 |
| [85001868](85001868/README.md) | Nogales Steam Laundry Building | Nogales | `35de5eae-0851-479d-8b3e-84922e4d494e` | finished | PASS | 3.8 |
| [85001869](85001869/README.md) | Wise, J. E., Building | Nogales | `9a2e7b77-a2a0-4410-9e7f-f3f12d9b3791` | held | HELD | [{'label': 'Final', 'scores': '3/4/4/3/2 = 3.20'}] |
| [85001871](85001871/README.md) | Noon, A. S., Building | Nogales | `f4dfb810-45ea-47c0-a662-b80a57080b58` | held | HELD | [{'label': 'Final', 'scores': '3/4/4/3/2 = 3.20'}] |
| [85001872](85001872/README.md) | Three Mediterranean Cottages on Pajarito Street | Nogales | `011d7e7e-c07b-4b21-821c-01420f2e3827` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [85003107](85003107/README.md) | US Post Office and Immigration Station--Nogales Main | Nogales | `01984e1d-ae0b-4077-9a72-b0c7587186fd` | finished | PASS | 3.8 |
| [87001344](87001344/README.md) | US Custom House | Nogales | `be9661e5-5759-4079-86c1-6567fbc0b252` | finished | PASS | 3.6 |
| [87001437](87001437/README.md) | Tumacacori Museum | Tumacacori | `6105dde5-404c-416b-930e-dd553c7e0bfe` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/4/3 = 3.60'}] |
| [91000981](91000981/README.md) | Canelo School | Canelo | `dea1475a-9d08-4706-8830-0d072cc19889` | finished | PASS | 4.0 |
| [92001635](92001635/README.md) | Cady Hall | Patagonia | `15aeec1b-6275-4abd-9fe0-8d0df3fbd4c5` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/4/3 = 3.60'}] |

## Census refs without a sculpt script yet

- 00000004 Pennington Rural Historic Landscape — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 08000001 San Rafael Ranch Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 08001275 Little Outfit Schoolhouse, The — status unmatched, held: no defensible footprint: nearest candidate 270.3m score 0.0
- 66000193 Tumacacori National Monument — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 70000116 Tubac Presidio — status unmatched, held: site: tier S, never forced into a building footprint
- 71000119 Guevavi Mission Ruins — status unmatched, held: site: tier S, never forced into a building footprint
- 74000462 Finley, James, House — status unmatched, held: no defensible footprint: nearest candidate 304.5m score 0.0
- 75000361 Ruby — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85001865 Nogales Electric Light, Ice & Water Company Power House — status unmatched, held: no defensible footprint: nearest candidate 371.6m score 0.0
- 85001867 Montezuma Hotel — status unmatched, held: no defensible footprint: nearest candidate 0.0m score 90.0
- 85001870 Piscorski, Jose, Building — status unmatched, held: no defensible footprint: nearest candidate 0.0m score 90.0
- 85001873 10 Cottages on Short Street — status unmatched, held: no defensible footprint: nearest candidate 3.6m score 36.4
- 85001874 Crawford Hill Historic Residential District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85003407 Marsh Heights Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87002462 Atascosa Lookout House — status unmatched, held: no candidate footprint within 300m of NRHP point
- 88001635 Santa Cruz Bridge No. 1 — status unmatched, held: structure: tier S, never forced into a building footprint
- 93000513 Canelo Ranger Station — status unmatched, held: no defensible footprint: nearest candidate 126.3m score 0.0
- 94001195 Tubac Townsite Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
