# Cochise County, Arizona — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `arizona-cochise-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 76 · sculpt scripts: 43 · packages built: 43 · package failures: 0 · census refs without sculpt: 33
- Index counts: `{"entries": 76, "finished": 9, "held": 34, "queued": 0, "unmatched": 33, "publishableRefs": 9}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00001125](00001125/README.md) | Douglas, Walter, House | Bisbee | `dfdc181f-57d7-4d33-b0e1-4a4cc7715ac6` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/4/3 = 3.00'}] |
| [02000032](02000032/README.md) | Sacred Heart Church | Tombstone | `36ba3637-5887-47cd-9708-f48f9a69f9f5` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}] |
| [04000718](04000718/README.md) | Our Lady of Victory Catholic Church | Pearce | `0e0554d3-f84f-49bc-8047-95bae8965d64` | held | PASS | [{'label': 'Final', 'scores': '4/3/4/4/3 = 3.60'}] |
| [04000720](04000720/README.md) | Smith, J.H., Grocery Store and Filling Station | Dragoon | `efcaf9ca-d249-4883-b706-0ee84d2ddb8d` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/3 = 3.20'}] |
| [100000549](100000549/README.md) | Mountain View Officers' Club | Ft. Huachuca | `2af79043-8ada-4d37-9e60-6608df37e5f2` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [14000242](14000242/README.md) | U.S. Inspection Station--Douglas, Arizona | Douglas | `c5f8ae54-95fe-4ce8-9f53-f45a89f55f08` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}] |
| [71000111](71000111/README.md) | St. Paul's Episcopal Church | Tombstone | `27948504-8c01-497e-a6fa-ce50f1224a9a` | finished | PASS | 3.6 |
| [72000195](72000195/README.md) | Tombstone City Hall | Tombstone | `d3cde401-75ca-4408-a6a7-b09e37199512` | finished | PASS | 4.2 |
| [72000196](72000196/README.md) | Tombstone Courthouse | Tombstone | `2d535ff6-f380-4bbf-a343-a1ccc63791cf` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}] |
| [75000171](75000171/README.md) | Stafford Cabin | Willcox | `284755b3-9e4d-4578-80d1-32e9208993e2` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/3/3 = 3.20'}] |
| [76000371](76000371/README.md) | Gadsden Hotel | Douglas | `0f49b7b6-704a-41b5-bd9a-57a34dc03fdd` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
| [78000541](78000541/README.md) | Pearce General Store | Pearce | `e450cbd2-7780-4394-95e9-f7d5164fc955` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}] |
| [79000414](79000414/README.md) | Muheim House | Bisbee | `c432bddd-c1c7-4e2d-ac0f-329272a178ba` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/3/3 = 3.20'}] |
| [83002987](83002987/README.md) | Norton, John H., and Company Store | Willcox | `95c53152-67e7-4c02-8a2e-9f5e0297639b` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [84000647](84000647/README.md) | El Paso and Southwestern Railroad YMCA | Douglas | `c2270a5d-76bc-417e-a9cc-7920df71b731` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}] |
| [85003104](85003104/README.md) | US Post Office and Customs House--Douglas Main | Douglas | `5c097523-e780-4fd0-81b6-03fe0a502cd7` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}] |
| [86000792](86000792/README.md) | El Paso and Southwestern Railroad Passenger Depot--Douglas | Douglas | `d2509302-17f6-4896-946d-2be2b1b777a3` | finished | PASS | 3.6 |
| [87000736](87000736/README.md) | Hooker Town House | Willcox | `2b97b84a-62c7-47fe-856e-42fef80e8125` | finished | PASS | 3.6 |
| [87000737](87000737/README.md) | Briscoe, Benjamin E., House | Willcox | `fd36c8d6-2f96-40d6-93f4-79a89f0b9c97` | held | PASS | [{'label': 'Final', 'scores': '4/3/4/4/3 = 3.60'}] |
| [87000739](87000739/README.md) | Mee, Joe, House | Willcox | `654b1860-fcda-430c-a2a8-9373a1dda112` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}] |
| [87000740](87000740/README.md) | Willcox Women's Club | Willcox | `cb1333e9-cdf1-4764-97d8-b0c9b3760a5d` | held | HELD | [{'label': 'Final', 'scores': '3/3.5/3/3.5/2.5 = 3.10'}] |
| [87000743](87000743/README.md) | Johnson--Tillotson House | Willcox | `53c37505-0ecc-4100-81f7-216fb80fe486` | held | PASS | 3.5 |
| [87000744](87000744/README.md) | Soto, Pablo, House | Willcox | `20cba8c9-57c4-4c97-b06b-60a821cb3369` | held | PASS | 3.6 |
| [87000746](87000746/README.md) | Morgan House | Willcox | `e46ad283-dc27-41f1-b39c-30475691ac5c` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3 = 3.40'}] |
| [87000747](87000747/README.md) | Wilson, J. C., House | Willcox | `fad68ed7-0b23-4199-96df-9f455e005e51` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [87000748](87000748/README.md) | Crowley House | Willcox | `0236bac2-6081-443f-8ec3-107520d409d7` | held | HELD | [{'label': 'Final', 'scores': '4/3.5/4/3.5/2.5 = 3.50'}] |
| [87000749](87000749/README.md) | Gung'l, John, House | Willcox | `62dd7c48-b91d-41e9-87f0-422f5212ace7` | finished | PASS | 3.5 |
| [87000750](87000750/README.md) | Saxon, Harry, House | Willcox | `b1b4e400-5832-48c0-b883-7675e9c82e95` | held | PASS | 3.5 |
| [87002463](87002463/README.md) | Barfoot Lookout Complex | Portal | `50005b9f-06ac-4327-873f-d1ade42029e2` | finished | PASS | 3.8 |
| [87002468](87002468/README.md) | Monte Vista Lookout Cabin | Elfrida | `cbf83fec-774a-4327-8bc2-454fdeac9570` | held | PASS | [{'label': 'Final', 'scores': '4/3.5/3.5/3.5/3.5 = 3.60'}] |
| [87002469](87002469/README.md) | Silver Peak Lookout Complex | Portal | `9b9d5e31-d140-4acb-8261-141614fd341c` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4/3.5/3.5/3.5 = 3.60'}] |
| [91000026](91000026/README.md) | Naco Border Station | Naco | `5fa9cabb-5d29-4393-8c9e-77fa9614d671` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/4/3.5/3 = 3.40'}] |
| [93000514](93000514/README.md) | Cima Park Fire Guard Station | Douglas | `45d787be-0e7d-4289-b6ac-c79a5681ed89` | held | PASS | 3.6 |
| [93000517](93000517/README.md) | Portal Ranger Station | Portal | `c03fbb58-3a65-4117-ae6c-daf92b724588` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3.5/3.5/3 = 3.30'}] |
| [93000518](93000518/README.md) | Rustler Park Fire Guard Station | Douglas | `1d12843d-be5e-42cd-a00e-84c14a1eb4a0` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [94000072](94000072/README.md) | Oasis Court | Benson | `05b97774-bfa1-4dc9-915f-2954f8df4e0e` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [94000073](94000073/README.md) | Martinez, W. D., General Merchadise Store | Benson | `645427b7-be06-496a-9a53-5c513fe037f6` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [94000075](94000075/README.md) | Treu, Max, Territorial Meat Company | Benson | `c16cb1ff-9764-4b91-baaf-05836ae41e96` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2 = 3.20'}] |
| [94000076](94000076/README.md) | Redfield--Romine House | Benson | `47f3d1c0-00da-430a-86cf-ff96aa1d9d59` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [94000077](94000077/README.md) | Smith--Beck House | Benson | `55ef5d59-f1b1-4f70-9355-2c5b9c9f76cc` | held | PASS | 3.5 |
| [95001077](95001077/README.md) | Treu, John, House | Bisbee | `0002f583-b90a-474a-8662-c00c4636bfca` | finished | PASS | [{'label': 'Final', 'scores': '3/3.5/3.5/3.5/4 = 3.50'}] |
| [95001080](95001080/README.md) | St. Patrick's Roman Catholic Church | Bisbee | `6ad41023-b8ca-47dc-a219-f5b965c0f0a4` | held | PASS | [{'label': 'Final', 'scores': '3.5/4/4/3.5/3.5 = 3.70'}] |
| [96000759](96000759/README.md) | Kinjockity Ranch | Hereford | `9d671436-6304-4a92-ae18-e3648b5a2784` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3.5/3.5/2.5 = 3.20'}] |

## Census refs without a sculpt script yet

- 04001071 Evergreen Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 08001020 Chiricahua National Monument Historic Designed Landscape — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 08001312 Fry Pioneer Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 09000608 Schilling Ranch Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 10000233 Bisbee Residential Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100012280 Warren Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 11000174 Benson Historic Barrio — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 12000853 Camp Naco Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 15000168 Bowie School District No. 14 — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000168 Coronado National Memorial — status unmatched, held: structure: tier S, never forced into a building footprint
- 66000170 San Bernardino Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000171 Tombstone Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 71000109 Phelps Dodge General Office Building — status unmatched, held: no defensible footprint: best candidate score 15.0 at 219-264m, no convergence
- 72000194 Fort Bowie National Historic Site — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74000443 Fort Huachuca — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 75000336 Douglas Municipal Airport — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 76000370 Cochise Hotel — status unmatched, held: no candidate footprint returned
- 76000372 Grand Theatre — status unmatched, held: no defensible footprint: candidates score 0 at ~390-400m
- 80000368 Faraway Ranch Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80004487 Bisbee Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83002985 Bear Spring House, Guardhouse, and Spring — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83002986 Schwertner House — status unmatched, held: no defensible footprint: nearest 36.4m score 3.6, no convergence
- 85000145 Bisbee Woman's Club Clubhouse — status unmatched, held: no defensible footprint: best score 13.2, nearest 138.5m, no convergence
- 85000146 Douglas Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86002095 Douglas Residential Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87000751 Railroad Avenue Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87001793 Douglas Sonoran Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88001609 Douglas Underpass — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001659 Hereford Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 94000074 Hi Wo Company Grocery — status unmatched, held: no defensible footprint: candidates score 0 at ~370-381m
- 94000078 Apache Powder Historic Residential District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94000079 Benson Railroad Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 98000170 Geronimo Surrender Site — status unmatched, held: site: tier S, never forced into a building footprint
