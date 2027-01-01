# Routt County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-routt-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 26 · sculpt scripts: 19 · census refs without sculpt: 7
- Index counts: `{"entries": 26, "finished": 0, "held": 19, "queued": 0, "unmatched": 7, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00001624](00001624/README.md) | First National Bank Building | Steamboat Springs | `0d762742-03d9-42d7-8ad7-5feaeaf9ed59` | held | HELD | 2.7 |
| [02000538](02000538/README.md) | Routt County National Bank Building | Steamboat Springs | `eab4843f-3c8f-4e9c-ade8-b821a663311a` | held | HELD | 2.7 |
| [04000735](04000735/README.md) | Summit Creek Ranger Station | Columbine | `6aff1d1e-1f77-484f-92b7-2bf52390c260` | held | HELD | 3.0 |
| [05000782](05000782/README.md) | Crawford House | Steamboat Springs | `22eb7696-f936-403a-a3f1-a85031e859c8` | held | HELD | 2.4 |
| [07000790](07000790/README.md) | Steamboat Laundry Building | Steamboat Springs | `1bd49897-0974-452b-a011-364af7b2151f` | held | HELD | 2.6 |
| [07000839](07000839/README.md) | Christian Science Society Building | Steamboat Springs | `b93eaa92-4f59-4b1c-88d7-bfa58ec42ce1` | held | HELD | 2.9 |
| [07001113](07001113/README.md) | Mesa Schoolhouse | Steamboat Springs | `fc4528aa-b71e-4a08-950c-570ee88f501a` | held | HELD | 2.9 |
| [11000521](11000521/README.md) | Solandt Memorial Hospital | Hayden | `bc479906-017a-4f89-be42-cc933c49bdcb` | held | HELD | 3.1 |
| [11000877](11000877/README.md) | Steamboat Apartments | Steamboat Springs | `f1dc33eb-a4b3-4567-a3e2-180e8e02ff54` | held | HELD | 3.3 |
| [12001081](12001081/README.md) | Bell and Canant Mercantile--Crossan's M and A Market | Yampa | `e0793729-6d67-4a8c-97b8-9512eeb23e46` | held | HELD | 2.9 |
| [14000251](14000251/README.md) | Antlers Cafe and Bar | Yampa | `3656483c-e5ba-460f-b02d-952b18ca03ec` | held | HELD | 2.9 |
| [74000594](74000594/README.md) | Hahns Peak Schoolhouse | Hahns Peak | `1da9f011-32ba-440d-adc6-751f5604ef6f` | held | HELD | 3.2 |
| [78000884](78000884/README.md) | Steamboat Springs Depot | Steamboat Springs | `298f6f48-e4dc-4bc6-bec0-49cb36756182` | held | HELD | 2.7 |
| [82004860](82004860/README.md) | Rock Creek Stage Station | Toponas | `a882d767-395b-401a-bf70-7221814c8aa8` | held | HELD | 3.0 |
| [83001332](83001332/README.md) | Foidel Canyon School | Oak Creek | `763dccc7-243e-4c62-8e30-98661c58610e` | held | HELD | 3.3 |
| [90000871](90000871/README.md) | Bell Mercantile | Oak Creek | `11251155-82be-47fa-9ef2-8013a9061873` | held | HELD | 3.3 |
| [92001409](92001409/README.md) | Hayden Depot | Hayden | `bac1fe32-5420-4cad-91c9-5a627d820c22` | held | HELD | 2.9 |
| [95001148](95001148/README.md) | Maxwell Building | Steamboat Springs | `81fbcbc3-a7d6-4884-8da3-5145cf680c09` | held | HELD | 2.7 |
| [99001144](99001144/README.md) | Hayden Rooming House | Hayden | `e1ad908d-d40c-491d-951b-f3224fd1ca89` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 07000791 Columbine — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 08001010 Chamber of Commerce Building — status unmatched, held: no defensible footprint: nearest candidate 285.6m score 13.9
- 12000972 Kimsey--Bolten Ranch Rural Historic Landscape — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 14000387 Steamboat Springs Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 15000740 Hayden Co-Operative Elevator Company — status unmatched, held: structure: tier S, never forced into a building footprint
- 95000794 Perry--Mansfield School of Theatre and Dance — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97000047 Dawson--Carpenter Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
