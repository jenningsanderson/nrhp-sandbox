# Latah County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-latah-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 58 · sculpt scripts: 43 · packages built: 43 · package failures: 0 · census refs without sculpt: 15
- Index counts: `{"entries": 58, "finished": 6, "held": 37, "queued": 0, "unmatched": 15, "publishableRefs": 6}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01001302](01001302/README.md) | Hotel Rietmann | Troy | `894ec215-4eed-4634-8e38-93a0c1798db9` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3/3.5/3.5 = 3.30'}, {'label': 'Final', 'scores': '3.5/3.5/3/3/3.5 = 3.30'}] |
| [01001304](01001304/README.md) | Nu Art Theatre | Moscow | `96e0a4ff-1fe8-4bce-89de-198c9a094f21` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3/3.5/3.5 = 3.30'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3/3.5 = 3.40'}] |
| [01001305](01001305/README.md) | Kenworthy Theatre | Moscow | `5382cc05-23b7-41ec-ad36-699de76de2ca` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.5/2.5/3/2 = 2.50'}] |
| [03001368](03001368/README.md) | White Spring Ranch | Genesee | `d0275b5d-e6d0-4476-bfd5-a6f165b0794c` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3/2 = 3.10'}] |
| [08000251](08000251/README.md) | Soncarty, Edward and Ida, Barn | Potlatch | `8f1eba15-7774-40a4-b807-a7abe7dc3926` | finished | PASS | 4.3 |
| [09000293](09000293/README.md) | Nordby Farmstead | Genesee | `ce6b358c-2d59-4f14-96e5-a62c87dc38c2` | held | HELD | 2.8 |
| [09000294](09000294/README.md) | Snow, Arthur, House | Moscow | `10ae35ca-6485-48cf-84c9-abd550425470` | held | HELD | 3.4 |
| [09001281](09001281/README.md) | Cox Barn | Kendrick | `7f6c862f-98bf-4844-8ad6-39150f33de61` | held | HELD | 3.2 |
| [100000908](100000908/README.md) | Adams, Abram A., House | Juliaetta | `a771c6c0-90f1-46d4-a98a-89bf1ef73cb2` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}] |
| [100003175](100003175/README.md) | Campbell, Harry and Fern, House | Troy | `0d9637ef-6eff-4c05-8b1e-b040adde7647` | held | HELD | 2.8 |
| [100007014](100007014/README.md) | Mountain Home Grange Hall | Potlatch | `5d6eef94-baf0-448a-98a4-02eaeb710cf5` | held | HELD | 2.6 |
| [100009873](100009873/README.md) | Deary Garage | Deary | `f4811e85-5471-4975-a0c8-b85096f10661` | finished | PASS | 3.8 |
| [11000523](11000523/README.md) | Bohman, Axel, House | Troy | `da1600bb-dae6-4981-bb42-6615542373a5` | held | HELD | 2.6 |
| [11000524](11000524/README.md) | Troy Hospital | Troy | `6fb7f493-134a-43c2-8258-44298654adb8` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
| [11000862](11000862/README.md) | Lawrence, Russell, Farmstead | Deary | `748c11fb-67d7-4262-9287-cdf859779fa9` | held | HELD | 3.0 |
| [13000108](13000108/README.md) | Kendrick Fraternal Temple | Kendrick | `bc2cd485-44ee-40ba-815b-5629e50b9959` | held | HELD | 2.4 |
| [13000293](13000293/README.md) | Bohman, Ole, House | Troy | `da1600bb-dae6-4981-bb42-6615542373a5` | held | HELD | — |
| [73000686](73000686/README.md) | Moscow Post Office and Courthouse | Moscow | `16bd9219-b6f4-4ef3-9041-1ab4b2e19e1e` | finished | PASS | 3.6 |
| [74000743](74000743/README.md) | McConnell, W. J., House | Moscow | `5c4aa8c5-076a-425f-93e2-80b3eb1aa444` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2/2 = 2.60'}] |
| [77000465](77000465/README.md) | Cornwall, Mason, House | Moscow | `e17c4c0c-fdda-4e67-8512-b39110346285` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/4/3 = 3.60'}] |
| [77000466](77000466/README.md) | Memorial Gymnasium | Moscow | `bc0e5f93-c2ac-40d2-9f0a-a095269f6740` | held | HELD | [{'label': 'Final', 'scores': '2/3/2/3/2 = 2.40'}] |
| [77000467](77000467/README.md) | Ridenbaugh Hall | Moscow | `59e533ce-eb32-4ed4-b192-c72bf5064fb3` | finished | PASS | 3.6 |
| [78001072](78001072/README.md) | Administration Building, University of Idaho | Moscow | `41f87108-c610-4ff5-b99b-233891d5488a` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}, {'label': 'Final', 'scores': '3/4/3/3/4 = 3.40'}] |
| [78001073](78001073/README.md) | First Methodist Church | Moscow | `66aa6188-a8a5-4217-97bc-7c2c1d066fa5` | held | HELD | 2.8 |
| [78001074](78001074/README.md) | Hotel Moscow | Moscow | `9fbf3521-f9be-4bb4-bd81-b3facb041653` | held | HELD | 2.8 |
| [78001075](78001075/README.md) | Lieuallen, Almon Asbury, House | Moscow | `048f7f11-2f90-4e71-9660-85e761f37227` | held | HELD | 3.0 |
| [78001076](78001076/README.md) | McConnell-McGuire Building | Moscow | `8fa8df70-886e-4e7e-9526-095fb7a3d037` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}, {'label': 'Final', 'scores': '3/4/3/3/4 = 3.40'}] |
| [78001077](78001077/README.md) | Skattaboe Block | Moscow | `57d03ac2-fa38-44a6-a9fa-b23013623d4c` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}, {'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}] |
| [79000798](79000798/README.md) | Bethany Memorial Chapel | Kendrick | `b96805a7-a138-410c-97dc-a53e610a8ff1` | held | HELD | [{'label': 'Final', 'scores': '4/4/3/4/2 = 3.40'}] |
| [79000799](79000799/README.md) | Davids' Building | Moscow | `665012e1-48ef-45c3-9977-6bd4405a2412` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/3/3 = 2.80'}] |
| [79000800](79000800/README.md) | Moscow Carnegie Library | Moscow | `92bf7f14-940f-42dc-9fd6-809e91d2f895` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [82000351](82000351/README.md) | St. Joseph's Catholic Church | Bovill | `650d1d2c-aeb5-45b0-b40d-e15f9e561e17` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}] |
| [83000287](83000287/README.md) | University of Idaho Gymnasium and Armory | Moscow | `c3417ecd-cb96-4a97-8d48-c3d7f5840428` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/3/3 = 2.60'}] |
| [86002197](86002197/README.md) | American Legion Cabin | Potlatch | `59f1118f-3232-4c3e-a820-dc155e819426` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}, {'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}] |
| [86002199](86002199/README.md) | Boarding House | Potlatch | `11174355-61ba-4ace-81d9-d206eef1f463` | held | HELD | [{'label': 'Final', 'scores': '3/4/2/3/2 = 2.80'}] |
| [86002204](86002204/README.md) | Four-Room House | Potlatch | `9735b9e4-2618-4fe3-86b7-4239781e2550` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/2 = 3.00'}] |
| [86002208](86002208/README.md) | Terteling, Joseph A., House | Potlatch | `eed4686b-3b0d-4030-8220-41cf937c3aee` | held | HELD | [{'label': 'Final', 'scores': '4/4/3/4/2 = 3.40'}] |
| [86002210](86002210/README.md) | Three-Room House | Potlatch | `73996f33-46ca-44d8-bb80-2bf6c82f0cbc` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [93001335](93001335/README.md) | Sigma Alpha Epsilon Fraternity House | Moscow | `a680872b-94cc-4088-9d4e-476189b6104a` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/2/2 = 2.40'}] |
| [94000629](94000629/README.md) | Hotel Bovill | Bovill | `319ab1c8-b511-40d8-8a8e-4e0c85d37ac4` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2/2 = 2.60'}] |
| [96000945](96000945/README.md) | Kappa Sigma Fraternity, Gamma Theta Chapter | Moscow | `920d18a3-2ba0-49d6-b3b8-fa92118c83d0` | held | held | — |
| [97001649](97001649/README.md) | Bank of Juliaetta | Juliaetta | `57c23a53-c0d7-40d2-b875-3cdad975e893` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}] |
| [99000414](99000414/README.md) | Kirby, Thomas, House | Kendrick | `d63eedb0-fa32-46a0-b8d4-f194d3a7c4f5` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |

## Census refs without a sculpt script yet

- 05000710 Moscow Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 08000250 Deesten Farmstead — status unmatched, held: site: tier S, never forced into a building footprint
- 09001280 Bovill Opera House — status unmatched, held: no defensible footprint: nearest candidate 309.9m score 0.0
- 10000073 Troy Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100001920 Kendrick Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100010900 Sperry Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 79000796 Genesee Exchange Bank — status unmatched, held: no defensible footprint: nearest candidate 22.2m score 17.8
- 79000797 Vollmer Building — status unmatched, held: no defensible footprint: nearest candidate 21.6m score 18.4
- 80001329 Fort Russell Neighborhood Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86002201 Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86002206 Nob Hill Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86002211 Workers' Neighborhood Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 90000679 Freeze Community Church — status unmatched, held: no candidate footprint within 300m of NRHP point
- 92000416 Moscow High School — status unmatched, held: no defensible footprint: nearest candidate 7.9m score 32.1
- 95001058 Cordelia Lutheran Church — status unmatched, held: no candidate footprint within 300m of NRHP point
