# Grand Forks County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-grand_forks-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 73 · sculpt scripts: 60 · packages built: 60 · package failures: 0 · census refs without sculpt: 18
- Index counts: `{"entries": 73, "finished": 16, "held": 39, "queued": 0, "unmatched": 18, "publishableRefs": 18}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [04000700](04000700/README.md) | Grand Forks Mercantile Building 1898 | Grand Forks | `759db213-3c3c-4516-b1fb-1b8ede212560` | held | HELD | 2.9 |
| [06000533](06000533/README.md) | Grand Forks Near Southside Historic District (Boundary Increase) | Grand Forks | `32ce379e-7cd3-45aa-a149-5670ef0ad804` | held | HELD | 3.3 |
| [100005260](100005260/README.md) | Ben Franklin Elementary School | Grand Forks | `76d91fd0-05a2-477a-9b26-fc75863d188d` | held | HELD | 2.7 |
| [100005261](100005261/README.md) | Lewis and Clark Elementary School | Grand Forks | `c6d31184-af49-4618-8399-cd80196347ef` | held | HELD | 2.8 |
| [100005262](100005262/README.md) | Valley Junior High School | Grand Forks | `c37d232a-0723-431b-88c0-87d90b4149f7` | held | HELD | 2.4 |
| [100005263](100005263/README.md) | Viking Elementary School | Grand Forks | `7d248377-17c2-4108-8c08-45c0e47eaaa7` | held | HELD | 2.8 |
| [100005264](100005264/README.md) | West Elementary School | Grand Forks | `96551645-7e2f-4cd5-822a-dee3be50fcca` | held | HELD | 3.2 |
| [100005265](100005265/README.md) | Wilder Elementary School | Grand Forks | `e285c557-f9f6-42e7-a1f3-198a2dc8b74e` | held | HELD | 2.9 |
| [100005844](100005844/README.md) | Administration Building for the City of Grand Forks at the Grand Forks Airport | Grand Forks | `0eef8f1a-b549-4ba5-bf96-efa25d3429a5` | held | HELD | 3.3 |
| [100009452](100009452/README.md) | Chester Fritz Auditorium | Grand Forks | `4ac1d82f-da62-4da9-a7c5-46e74d481be8` | held | HELD | 3.4 |
| [11000603](11000603/README.md) | Kegs Drive-In, The | Grand Forks | `d43acb48-24ff-44f0-a8a8-ca52e57e664e` | held | HELD | 3.2 |
| [11000745](11000745/README.md) | B'nai Israel Synagogue and Montefiore Cemetery | Grand Forks | `cfd27ad2-a212-48e6-a136-9f5ee0bcc3dc` | held | HELD | 3.1 |
| [13000633](13000633/README.md) | Hariman Sanatorium | Grand Forks | `b1de6d19-9ebe-406f-8bd6-2ad38a1b3bdc` | held | HELD | 3.0 |
| [13000634](13000634/README.md) | Skarsbo Apartments | Grand Forks | `416d6617-8152-46e9-8dc2-f8e91f7a2410` | held | HELD | 3.1 |
| [14000900](14000900/README.md) | Wells--Denbrook Architects Office Building | Grand Forks | `0ac782c8-b94b-40cb-8a57-4f9f5b071293` | held | HELD | 3.3 |
| [16000457](16000457/README.md) | St. Michael's Parochial School | Grand Forks | `eb7a6509-aee2-453d-8fba-cd1727118212` | held | HELD | 2.8 |
| [73001384](73001384/README.md) | Oxford House | Grand Forks | `f27ff9db-c274-43f5-aec7-46c64957f6b6` | finished | PASS | 3.5 |
| [76001354](76001354/README.md) | U.S. Post Office and Courthouse | Grand Forks | `dcee6772-0a66-49b5-bac8-0c59394bf6f0` | held | HELD | 3.4 |
| [80002913](80002913/README.md) | Grand Forks County Courthouse | Grand Forks | `2ad42600-d23f-4180-9bfa-f737314c3e34` | finished | PASS | 3.7 |
| [80002914](80002914/README.md) | Linwell, Martin V., House | Northwood | `b6f3eeaa-e0fe-4855-8692-dcad036164f8` | held | HELD | 3.3 |
| [82001316](82001316/README.md) | Building at 205 DeMers Ave. | Grand Forks | `be6fd2ce-212f-486c-b6b3-6bfef57ad371` | held | HELD | 2.8 |
| [82001317](82001317/README.md) | Building at 312 Kittson Ave. | Grand Forks | `8ee067f3-66e1-4609-a763-2609055d6e05` | held | HELD | 3.1 |
| [82001320](82001320/README.md) | Dakota Block | Grand Forks | `16cf83a2-7502-47cf-b5f5-e8bb5cbb72cd` | held | HELD | 3.4 |
| [82001323](82001323/README.md) | First National Bank | Grand Forks | `4c864433-4100-4280-b16c-abb14e6b9e9f` | held | HELD | 3.4 |
| [82001325](82001325/README.md) | Grand Forks City Hall | Grand Forks | `3ee40b10-0e56-41bd-9ac3-f2109eb74bd0` | finished | PASS | 3.5 |
| [82001326](82001326/README.md) | Grand Forks Herald | Grand Forks | `854c56c9-cb5c-43c3-b01e-0dd9d78fe807` | held | HELD | 3.2 |
| [82001327](82001327/README.md) | Grand Forks Mercantile Co. | Grand Forks | `759db213-3c3c-4516-b1fb-1b8ede212560` | held | HELD | 2.7 |
| [82001328](82001328/README.md) | Hook and Ladder No. 1 and Hose Co. No. 2 | Grand Forks | `ba258cab-c551-43ab-808f-ca864875d1c6` | held | HELD | 3.3 |
| [82001329](82001329/README.md) | Iddings Block | Grand Forks | `7890fe1b-a1ad-48f8-89a5-02c24f90305c` | held | HELD | 2.8 |
| [82001330](82001330/README.md) | Lyons Garage | Grand Forks | `a9643414-b63d-4aa6-8a24-6998b4bfbad1` | held | HELD | 3.2 |
| [82001331](82001331/README.md) | Masonic Temple | Grand Forks | `e869c330-afc5-4be4-8396-c817d2f05f3d` | finished | PASS | 3.5 |
| [82001333](82001333/README.md) | Northern Pacific Depot and Freight House | Grand Forks | `8572d0b4-53bc-4a19-ad3c-df8e41dae65d` | held | HELD | 3.1 |
| [82001334](82001334/README.md) | Odd Fellows Block | Grand Forks | `16cf83a2-7502-47cf-b5f5-e8bb5cbb72cd` | finished | PASS | 3.6 |
| [82001336](82001336/README.md) | Roller Office Supply | Grand Forks | `7890fe1b-a1ad-48f8-89a5-02c24f90305c` | held | HELD | 2.3 |
| [82001337](82001337/README.md) | Speed Printing | Grand Forks | `438e5c29-1b30-4f49-93d7-d550530b84c0` | finished | PASS | 3.5 |
| [82001338](82001338/README.md) | St. John's Block Commercial Exchange | Grand Forks | `be6fd2ce-212f-486c-b6b3-6bfef57ad371` | finished | PASS | 3.7 |
| [82001339](82001339/README.md) | Stratford Building | Grand Forks | `ea84da09-1d8e-4c51-bf9f-a89c3029cc79` | held | HELD | 3.4 |
| [82001340](82001340/README.md) | Telephone Co. Building | Grand Forks | `958654f2-f62e-4bf2-a2d2-846e3cd5e6bf` | held | HELD | 3.4 |
| [82001342](82001342/README.md) | Wright Block | Grand Forks | `d7bcad09-5a24-4ab3-9dfa-9397c6bec47f` | held | HELD | 3.2 |
| [83001933](83001933/README.md) | DeRemer, Joseph Bell, House | Grand Forks | `9adeb86b-2bf9-4d0a-8a77-e0dd28389973` | held | HELD | 2.8 |
| [83001934](83001934/README.md) | Edgar Building | Grand Forks | `d6028010-2e9e-446d-8b5c-48cb65ffa8ab` | finished | PASS | 3.6 |
| [83001935](83001935/README.md) | Finks and Gokey Block | Grand Forks | `210d67c6-a340-4aeb-86e8-4efa43580014` | held | HELD | 3.3 |
| [83001936](83001936/README.md) | Grand Forks Woolen Mills | Grand Forks | `769f2da0-6e6d-47f3-9636-3b7e3d464bad` | held | HELD | 3.4 |
| [86000166](86000166/README.md) | Wheeler, Dr. Henry, House | Grand Forks | `6acaf69d-ac55-443d-92f4-ce83e5f4271e` | finished | PASS | 3.5 |
| [86002655](86002655/README.md) | Clifford, George B., House | Grand Forks | `43fc1663-b6f3-4ced-9408-caf29ee2053b` | finished | PASS | 3.5 |
| [86002752](86002752/README.md) | Funseth, Carlott, Round Barn | Kempton | `7a918716-26d1-435c-b52e-5fb417d54d64` | held | HELD | 3.3 |
| [87002010](87002010/README.md) | Campbell, Thomas D., House | Grand Forks | `fb0cdcdd-f2b1-47b4-973f-043ff03a52af` | held | HELD | 3.0 |
| [88000983](88000983/README.md) | St. Michael's Church | Grand Forks | `eb7a6509-aee2-453d-8fba-cd1727118212` | held | HELD | 3.3 |
| [89002031](89002031/README.md) | Great Northern Freight Warehouse and Depot | Grand Forks | `19bae541-b7e7-4c0e-97bc-3189888faaf2` | held | HELD | 3.5 |
| [90000600](90000600/README.md) | Larimore City Hall | Larimore | `43340a76-91f6-4075-acab-dfb904050c66` | held | HELD | 3.2 |
| [90002191](90002191/README.md) | Avalon Theater | Larimore | `14d5b79d-682b-4427-8bb7-7adbd8c2c8f2` | finished | PASS | 3.8 |
| [91001906](91001906/README.md) | United Lutheran Church | Grand Forks | `699389ef-19d9-48b4-9ff8-084a3440db14` | held | HELD | 2.7 |
| [92000035](92000035/README.md) | Washington School | Grand Forks | `5e24af8e-8b33-497a-9045-bec46b7d0fbd` | finished | PASS | 3.6 |
| [92000433](92000433/README.md) | North Dakota Mill and Elevator | Grand Forks | `f86124dd-89cb-4428-b4a8-2fbb77dc37d9` | held | HELD | 2.6 |
| [94000058](94000058/README.md) | Kelly, J. Nelson, House | Grand Forks | `8731ad97-9e97-45ef-9104-d38506dc7bbf` | finished | PASS | 3.5 |
| [94000555](94000555/README.md) | Dinnie Apartments | Grand Forks | `014a7fb5-94c8-409e-883a-109257c5e257` | held | HELD | 3.1 |
| [95000468](95000468/README.md) | St. Michael's Hospital and Nurses' Residence | Grand Forks | `50370b4c-d597-4a6c-b538-78df2749313e` | finished | PASS | 3.5 |
| [95000469](95000469/README.md) | Beare, Harriet and Thomas, House | Grand Forks | `d723b1a9-f4a0-4142-baaf-dbec50f7a110` | finished | PASS | 3.5 |
| [99000274](99000274/README.md) | South Junior High School | Grand Forks | `8f2f99f5-1f87-461a-a9f9-7cae76079447` | held | HELD | 3.0 |
| [99001048](99001048/README.md) | Metropolitan Opera House | Grand Forks | `ac091d24-b39d-4902-9d95-f17b880ef50f` | finished | PASS | 3.9 |

## Census refs without a sculpt script yet

- 04000757 Grand Forks Near Southside Historic District — status unmatched, held: district - census only, no single building footprint (tier district)
- 05001475 Downtown Grand Forks Historic District — status unmatched, held: district - census only (tier district)
- 07000181 Grand Forks Riverside Neighborhood Historic District — status unmatched, held: district - census only (tier district)
- 08001233 University of North Dakota Historic District — status unmatched, held: district - census only (tier district)
- 08001262 Grand Forks County Fairgrounds WPA Structures — status unmatched, held: WPA fairgrounds structures plural (grandstand, gateways, kiosk, admin) - tier S, no single defensible building footprint
- 10000424 WPA Stone Structures in Memorial Park and Calvary Cemetery — status unmatched, held: object - WPA stone structures in park/cemetery, tier S
- 10000605 Blome, R. S., Granitoid Pavement in Grand Forks (Boundary Decrease) — status unmatched, held: structure - granitoid pavement segments, tier S, never forced into building footprint
- 100009437 Baukol Historic District — status unmatched, held: district - census only (tier district); NRHP point also ~40km south of stated Grand Forks addresses
- 82001315 Building at 201 S. 3rd St. — status unmatched, held: unmatched tier B - 1.5-story frame building gone; nearest footprint is 3850.9m2 parking at 32.1m, no building footprint at 201 S. 3rd St.
- 82001318 Building at 317 S. 3rd St. — status unmatched, held: unmatched tier B - no footprint within ~280m in candidates/rematch; building at 317 S. 3rd St. demolished/no Overture footprint
- 82001332 New Hampshire Apartments — status unmatched, held: unmatched: STATUS Removed, nearest 10.6m score29.4 is 2386m2 merged block, no footprint identity for demolished/removed apartments
- 82001341 Viets Hotel — status unmatched, held: unmatched: STATUS Removed, nearest candidate 298m, no footprint
- 91001583 Blome, R. S., Granitoid Pavement in Grand Forks — status unmatched, held: unmatched: structure (granitoid pavement), tier S, never forced into building footprint
- 94001074 House at 1648 Riverside Drive — status unmatched, held: unmatched: STATUS Removed, nearest candidate 287m, no footprint
- 97000175 Northwood Bridge — status unmatched, held: unmatched: structure bridge, STATUS Removed, nearest 178m, tier S
- 97000176 Midway Bridge — status unmatched, held: unmatched: structure bridge, tier S, nearest building 185m+
- 97000178 Ost Valle Bridge — status unmatched, held: unmatched: structure bridge, tier S, no building footprint
- 99000844 Sorlie Memorial Bridge — status unmatched, held: unmatched: structure Sorlie Memorial Bridge, tier S, nearest building 267m
