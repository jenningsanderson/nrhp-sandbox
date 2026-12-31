# Gila County, Arizona — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `arizona-gila-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 43 · sculpt scripts: 18 · packages built: 18 · package failures: 0 · census refs without sculpt: 25
- Index counts: `{"entries": 43, "finished": 2, "held": 16, "queued": 0, "unmatched": 25, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000465](00000465/README.md) | Soderman Building | Miami | `270cffdc-1dc1-4d4e-b0a9-5afca985e6bd` | held | PASS | 3.6 |
| [00001165](00001165/README.md) | Randall, Alfred Jason, House | Pine | `9e8a21bf-17f5-430c-9a3f-0671e553a00a` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/4 = 3.40'}] |
| [00001591](00001591/README.md) | Bullion Plaza School | Miami | `9e1adce4-2d6e-4cb8-99a8-b2b4f2bd575a` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}] |
| [04000146](04000146/README.md) | Miller, Pryor, House | Pine | `64dcc067-2093-41e9-ae03-c69047380c7c` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/4/4 = 3.80'}] |
| [04001073](04001073/README.md) | Ox Bow Inn | Payson | `691646de-386c-41c8-bfaa-2d7c6674b634` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [05000137](05000137/README.md) | Miami Community Church | Miami | `0fffa3f6-570b-4440-98f3-e31072e1ce14` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}] |
| [05000422](05000422/README.md) | Strawberry School | Strawberry | `4f4b51f6-66b5-4299-99d9-e764ad8cfaa3` | held | HELD | [{'label': 'Final', 'scores': '2/3/2/3/4 = 2.80'}] |
| [07001332](07001332/README.md) | Our Lady of the Blessed Sacrament Church | Miami | `033c73cd-8c83-4ee5-98df-46a60b7ca872` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/3/3 = 3.20'}] |
| [10000734](10000734/README.md) | Tonto National Monument Visitor Center | Gila | `ba50a5b2-7764-4b14-bbda-cb865ff33802` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}] |
| [75000347](75000347/README.md) | Gila County Courthouse | Globe | `0f00162d-54d3-49e3-8062-4446eb5fba64` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}] |
| [77000234](77000234/README.md) | St. John's Episcopal Church | Globe | `1298a7cb-2b50-4724-8f46-0fe7e6f9fa1f` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/4/3 = 3.60'}] |
| [83003448](83003448/README.md) | Holy Angels Church | Globe | `837e4cbe-8d81-4db9-8bb4-8fd82b94a41a` | held | PASS | [{'label': 'Final', 'scores': '4/3/3/4/4 = 3.60'}] |
| [86001558](86001558/README.md) | Natural Bridge Lodge | Payson | `2b6357af-eb0a-49d1-9726-20248332da01` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/3/3 = 3.20'}] |
| [87002493](87002493/README.md) | Diamond Point Lookout Cabin | Tonto Village | `86008617-eacb-4be7-a957-2475a95f9c76` | held | HELD | [{'label': 'Final', 'scores': '2/3/1/3/4 = 2.60'}] |
| [88000233](88000233/README.md) | International House | Globe | `10d82455-e153-48e6-aba6-49bc5a2e81a8` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [90000875](90000875/README.md) | Globe Mine Rescue Station | Globe | `05bc5dcc-e6c1-43bb-bb09-f87256780cf6` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}] |
| [93000526](93000526/README.md) | Pinal Ranger Station | Globe | `c97a8116-79f7-4a66-89aa-22fe87f4ab39` | held | PASS | [{'label': 'Final', 'scores': '4/3/4/3/4 = 3.60'}] |
| [99000108](99000108/README.md) | Perkins Store | Young | `b6e5d932-ac06-430c-92a4-6839daae0b7f` | held | PASS | [{'label': 'Final', 'scores': '4/3/4/4/3 = 3.60'}] |

## Census refs without a sculpt script yet

- 05000068 Pine Community Center Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100006316 Hunt Farmstead Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 11000205 La Santa Cruz de Globe — status unmatched, held: site: tier S, never forced into a building footprint
- 14000420 Thompson Draw Summer Homes Unit 1 Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 77000235 Gila Pueblo — status unmatched, held: point-in candidate is 2274m2 campus merged footprint, no separable building
- 78000545 Dominion Hotel — status unmatched, held: no candidate at point, likely redeveloped, no hotel footprint
- 81000135 Coolidge Dam — status unmatched, held: structure: tier S, never forced into a building footprint
- 84000648 Besh-Ba-Gowah — status unmatched, held: site: tier S, never forced into a building footprint
- 85003106 US Post Office and Courthouse--Globe Main — status unmatched, held: NRHP point ~1km offset, no name/size convergent candidate
- 87000860 Elks Building — status unmatched, held: NRHP point ~900m offset, no defensible candidate
- 87000861 Gila Valley Bank and Trust Building — status unmatched, held: NRHP point offset, nearest at wrong location
- 87000862 Globe Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88001604 Salt River Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001608 Salt River Canyon Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001619 Black River Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001620 Fossil Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001689 Reppy Avenue Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001690 Cordova Avenue Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001691 Inspiration Avenue Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001692 Keystone Avenue Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001693 Miami Avenue Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 89000265 Tonto National Monument, Lower Ruin (AZ U:8:047A ASM) — status unmatched, held: site: tier S, never forced into a building footprint
- 89000266 Tonto National Monument, Upper Ruin (AZ U:8:048 ASM) — status unmatched, held: site: tier S, never forced into a building footprint
- 93000527 Pleasant Valley Ranger Station — status unmatched, held: zero candidates in Overture match data
- 98000144 Theodore Roosevelt Dam National Register District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
