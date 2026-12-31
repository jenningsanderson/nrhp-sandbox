# Canyon County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-canyon-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 44 · sculpt scripts: 31 · packages built: 31 · package failures: 0 · census refs without sculpt: 13
- Index counts: `{"entries": 44, "finished": 10, "held": 21, "queued": 0, "unmatched": 13, "publishableRefs": 10}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000756](00000756/README.md) | Dorman, Henry W. and Ida Frost, House | Caldwell | `b0123b81-192e-454e-b1de-d8eaf3afd5de` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3/3.5/3.5 = 3.4'}, {'label': 'Final', 'scores': '3.5/3.5/3/3/3.5 = 3.3'}] |
| [05000735](05000735/README.md) | Lockman, Jacob P. House | Nampa | `63c3ae61-bf17-4845-a017-8ce3a62774cc` | held | HELD | [{'label': 'Final', 'scores': '3/3.5/3.5/3.5/1.5 = 3.0'}] |
| [100009871](100009871/README.md) | Melba I.O.OF. Lodge Hall | Melba | `a9506f53-ccd8-47d7-8d3c-a3d2eb011964` | held | HELD | [{'label': 'Final', 'scores': '3/2.5/2.5/3/4 = 3.0'}, {'label': 'Final', 'scores': '3/2.5/2.5/3/4 = 3.0'}] |
| [13000002](13000002/README.md) | Nampa Valley Grange No.131 | Nampa | `df0a5a26-8a03-42de-8d27-177822fe2107` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3/2.5/2 = 2.8'}] |
| [14000504](14000504/README.md) | Mercy Hospital | Nampa | `8805a50a-8c3c-4191-8cd5-f296dd0c076b` | held | HELD | [{'label': 'Final', 'scores': '3/3.5/3/3/2.5 = 3.0'}, {'label': 'Final', 'scores': '3/3.5/2.5/3/2.5 = 2.9'}] |
| [72000438](72000438/README.md) | Nampa Depot | Nampa | `27a18ff6-3da1-47ee-a454-ab50fc4b03d1` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3/3.5/4 = 3.4'}, {'label': 'Final', 'scores': '3.5/3/3/3.5/4 = 3.4'}] |
| [73000683](73000683/README.md) | Middleton Substation | Middleton | `3b415947-85e2-491a-bbb5-b122f41537fc` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.3'}] |
| [76000670](76000670/README.md) | Farmers and Merchants Bank | Nampa | `574b820e-692d-42ba-a37e-2470747fea15` | held | HELD | [{'label': 'Final', 'scores': '3/3.5/3.5/3.5/2 = 3.1'}] |
| [78001055](78001055/README.md) | Blatchley Hall | Caldwell | `96bfbe4f-85b7-4592-9d24-575854ce30c8` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2.5 = 2.9'}, {'label': 'Final', 'scores': '3/3/3/3/2.5 = 2.9'}] |
| [78001056](78001056/README.md) | Sterry Hall | Caldwell | `e80633ae-c456-4879-a52b-67c7d93d96f8` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3/3.5/2.5 = 3.2'}] |
| [78001057](78001057/README.md) | Horse Barn | Nampa | `75796a7f-96e0-4170-b276-1eb37f107713` | finished | PASS | [{'label': 'Final', 'scores': '4/3.5/3.5/3.5/4 = 3.7'}] |
| [79000784](79000784/README.md) | Caldwell Carnegie Library | Caldwell | `fe3552af-bc58-4fc6-a271-726384889251` | finished | PASS | 3.8 |
| [80001295](80001295/README.md) | Little, Thomas K., House | Caldwell | `114e45a0-514f-4950-b6fd-069d1fdedfbc` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.0/3.0/3.5/3.5 = 3.20'}, {'label': 'Final', 'scores': '3.5/3.0/3.0/4.0/3.5 = 3.40'}] |
| [82000322](82000322/README.md) | Caldwell Odd Fellow Home for the Aged | Caldwell | `446cacbe-1b1c-49c9-9c05-1c14b58704fe` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.0/3.0 = 3.30'}] |
| [82000323](82000323/README.md) | Dewey, E. H., Stores | Nampa | `574b820e-692d-42ba-a37e-2470747fea15` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.0/2.5/3.5/2.5 = 2.90'}] |
| [82000324](82000324/README.md) | Idaho State Sanitarium Administration Building | Nampa | `537c2f71-aa47-415f-819e-8295c3b7c36d` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.0/3.0/3.0/2.5 = 2.90'}] |
| [82000326](82000326/README.md) | Nampa American Legion Chateau | Nampa | `9cf294b7-b083-4861-8aff-c4cacb78f62b` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.0/3.0/3.5/4.0 = 3.40'}, {'label': 'Final', 'scores': '3.5/3.0/3.0/3.5/3.5 = 3.30'}] |
| [82000328](82000328/README.md) | Nampa First Methodist Episcopal Church | Nampa | `2c843b6d-74ef-4a90-93e0-4b5251ad8851` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.0/3.5/3.0/3.5 = 3.30'}, {'label': 'Final', 'scores': '3.5/3.5/3.0/3.0/3.5 = 3.30'}] |
| [82000329](82000329/README.md) | Nampa and Meridian Irrigation District Office | Nampa | `89ceacea-155f-4bbb-ac36-e4551a7691ee` | finished | PASS | 4.0 |
| [82000330](82000330/README.md) | Nampa Presbyterian Church | Nampa | `bbe45130-d7e9-4523-9e58-42a4e73aa316` | finished | PASS | 3.7 |
| [82000331](82000331/README.md) | Roswell Grade School | Roswell | `5ff2156a-b35d-4b8e-891b-0c3fe38d1215` | finished | PASS | [{'label': 'Final', 'scores': '2.5/3.5/3.0/3.5/3.0 = 3.10'}, {'label': 'Final', 'scores': '3.5/3.5/3.0/3.5/4.0 = 3.50'}] |
| [82000332](82000332/README.md) | St. Mary's Catholic Church | Caldwell | `db6c9ef8-6ae2-4f37-b1db-7df17b09d8b8` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.0/4.0/3.0 = 3.40'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/4.0/3.0 = 3.50'}] |
| [82000333](82000333/README.md) | St. Paul's Rectory and Sisters' House | Nampa | `2b240042-798a-4c8c-a6d3-efea269c7940` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.0/2.5 = 3.20'}] |
| [82000334](82000334/README.md) | Sacred Hearts of Jesus and Mary Church | Parma | `e559f04a-a6f0-442d-8d67-d1f902b9cbff` | held | HELD | [{'label': 'Final', 'scores': '4.0/4.0/3.5/4.0/2.5 = 3.60'}] |
| [82000335](82000335/README.md) | Steunenberg, A. K., House | Caldwell | `20de0e35-eae6-4e73-8983-7e6e502a8efe` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.5/4.0/3.5 = 3.50'}] |
| [82000389](82000389/README.md) | Peckham Barn | Wilder | `04b0efb1-0c87-47cf-accf-c611be5ac344` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.0/2.5 = 3.20'}] |
| [82002510](82002510/README.md) | Strahorn, Carrie Adell, Memorial Library | Caldwell | `c4555047-8f28-4e60-ba3d-0ae5324c21f8` | finished | PASS | 3.9 |
| [86002163](86002163/README.md) | Wiley, Orton H., House | Nampa | `583a0ac2-2e07-4a9a-ad63-5879d687deb6` | finished | PASS | 3.6 |
| [89000131](89000131/README.md) | US Post Office--Caldwell Main | Caldwell | `2ac864ba-f884-40f1-a911-246f3f6fbc7d` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.5/3.0/3.5/2.5 = 3.10'}] |
| [93000386](93000386/README.md) | Beale, F. F., House | Caldwell | `b9b03cb7-d217-4c39-9663-4dc625686c17` | held | HELD | [{'label': 'Final', 'scores': '4/3/3.5/3.5/2.5 = 3.30'}] |
| [99001278](99001278/README.md) | Obendorf, George, Gothic Arch Truss Barn | Wilder | `4096115b-9bee-4bf8-a0c6-1e9f5c8dea66` | finished | PASS | 4.2 |

## Census refs without a sculpt script yet

- 02001064 Caldwell Residential Historic District — status unmatched, held: no defensible footprint: nearest candidate 0.8m score 69.2
- 07000003 Boise River and Canal Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 07000164 Nampa Neighborhood Historic District, Old — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74000736 Fort Boise and Riverside Ferry Sites — status unmatched, held: site: tier S, never forced into a building footprint
- 79000785 North Caldwell Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79000786 Stewart, A. H., House — status unmatched, held: NRHP point inside Parma Post Office footprint; nearby house rectangle unproven vs documented NW cottage
- 80001296 Rice, John C., House — status unmatched, held: house relocated 1983 from 1520 Cleveland to College Ave, moving again; original-site candidates not the house
- 82000327 Nampa Department Store — status unmatched, held: extant 1307 1st St S but candidates 85-135m2 fragments vs documented 90x89.5ft (~748m2)
- 82002509 Caldwell Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83000284 Nampa Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85000967 Nampa City Hall — status unmatched, held: demolished 1991 (City of Nampa walking tour); site now library/fountain plaza; candidates are library/neighbours
- 89000132 US Post Office--Nampa Main — status unmatched, held: no defensible footprint: nearest candidate 15.0m score 25.0
- 94000631 Houlder, Ellen, Farm — status unmatched, held: no defensible footprint: nearest candidate 413.7m score 30.0
