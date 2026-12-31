# Grafton County, New-Hampshire — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-hampshire-grafton-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 72 · sculpt scripts: 36 · packages built: 36 · package failures: 0 · census refs without sculpt: 36
- Index counts: `{"entries": 72, "finished": 25, "held": 11, "queued": 0, "unmatched": 36, "publishableRefs": 25}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03000526](03000526/README.md) | Abbie Greenleaf Library | Franconia | `f8f5f749-e945-449e-be61-cf28fae0cca4` | held | HELD | [{'label': 'Final', 'scores': '4/4/3/4/2 = 3.4'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/2 = 3.6'}] |
| [05000971](05000971/README.md) | Chapel of the Holy Cross | Holderness | `a1d8e807-583d-41c7-bddb-e12e69d1f570` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/3 = 3.8'}] |
| [100001318](100001318/README.md) | Enfield Center Town House | Enfield | `3b975b27-a91e-4fcd-a132-ce5d1b0b98e2` | finished | PASS | [{'label': 'Final', 'scores': '3/4/4/4/3 = 3.6'}] |
| [100008224](100008224/README.md) | Lower Intervale Grange | Plymouth | `d20e7882-1574-49ae-bc2a-19550830878d` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/4/2 = 3.4'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/2 = 3.6'}] |
| [100009661](100009661/README.md) | Littleton Community House & Annex | Littleton | `3303337e-bc6b-4bf7-b17a-affada1ecb05` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.0'}, {'label': 'Re-Judge', 'scores': '4/3/4/3/2 = 3.2'}, {'label': 'Re-Judge', 'scores': '4/3/4/3/3 = 3.4'}] |
| [15000668](15000668/README.md) | Bristol Town Hall | Bristol | `54bbeebf-3623-4f07-a812-8f5088704dea` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/4 = 3.8'}] |
| [72001598](72001598/README.md) | Canaan Meetinghouse | Canaan | `301b989e-bc51-4f8e-8956-4397987490d1` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/4/4 = 3.8'}] |
| [73000164](73000164/README.md) | Littleton Town Building | Littleton | `9572e027-b656-4ff2-8b0a-8408e02b2791` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/4 = 3.4'}, {'label': 'Re-Judge', 'scores': '4/3/4/4/4 = 3.8'}] |
| [73002296](73002296/README.md) | Felsengarten | Bethlehem | `4a1030e8-a5cb-41e8-b4ec-2ffadffb76be` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/4/4 = 3.6'}] |
| [76000126](76000126/README.md) | Frost Place | Franconia | `b95f6c31-8d40-48ab-9efd-751b6445ba71` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/4/3 = 3.4'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/3 = 3.8'}] |
| [78000338](78000338/README.md) | Whipple House | Ashland | `a9c010cf-aa4a-4ea1-b8e4-01f986c5f543` | finished | PASS | [{'label': 'Final', 'scores': '3/4/4/4/3 = 3.6'}] |
| [80000284](80000284/README.md) | Dorchester Community Church | Dorchester | `4f827e81-1e0b-46ec-b7b7-c28b92dd28f8` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/5 = 4.2'}] |
| [80000285](80000285/README.md) | Goodall-Woods Law Office | Bath | `bae9625e-b83c-4209-9174-e2da6854d03e` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/4/3 = 3.4'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/3 = 3.8'}] |
| [80000286](80000286/README.md) | Lane, Edward H., House | Littleton | `48278692-07d3-4d37-b8f0-59b420450ead` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.0'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/2 = 3.6'}] |
| [80000287](80000287/README.md) | Lisbon Inn | Lisbon | `755c33f6-8904-4e42-b20e-1293434522f4` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/4 = 4.0'}] |
| [80000288](80000288/README.md) | Woodsville Opera Building | Woodsville | `aa5bcec9-a088-4e0a-876b-58674afaccda` | finished | PASS | [{'label': 'Final', 'scores': '2/3/3/3/4 = 3.0'}, {'label': 'Re-Judge', 'scores': '3/4/4/4/4 = 3.8'}] |
| [82000617](82000617/README.md) | Ashland Railroad Station | Ashland | `36c0bded-c2f4-492f-8642-fa88101655c6` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/4 = 3.8'}] |
| [82001674](82001674/README.md) | Burt--Cheney Farm | Bethlehem | `8976cbcb-a149-4824-9c13-8466ce1bec72` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/4/2 = 3.2'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/2 = 3.6'}] |
| [82001675](82001675/README.md) | Dow Academy | Franconia | `935d9e30-553e-4852-8aed-3f2c2d31d4fa` | held | HELD | [{'label': 'Final', 'scores': '3/4/2/3/2 = 2.8'}, {'label': 'Re-Judge', 'scores': '3/4/3/3/2 = 3.0'}, {'label': 'Re-Judge', 'scores': '3/4/3/3/2 = 3.0'}] |
| [82001676](82001676/README.md) | Lovett's by Lafayette Brook | Franconia | `b502958f-1083-460c-adf9-d82a7cff9bde` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/4/3 = 3.4'}, {'label': 'Re-Judge', 'scores': '3/4/4/4/3 = 3.6'}] |
| [82001677](82001677/README.md) | Old Grafton County Courthouse | Plymouth | `36f20b7a-2baf-4ce3-ad72-ab76fad26d2e` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/4 = 4.0'}] |
| [82001678](82001678/README.md) | Thayer's Hotel | Littleton | `fc11ad6a-413a-4d03-823a-8ea6b069d7e3` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.2'}, {'label': 'Re-Judge', 'scores': '3/4/4/4/3 = 3.6'}] |
| [83001137](83001137/README.md) | Ashland Junior High School | Ashland | `8433169d-4d4d-4699-b008-00de82b15d76` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/4/2 = 3.2'}, {'label': 'Re-Judge', 'scores': '3/4/4/4/2 = 3.4'}, {'label': 'Re-Judge', 'scores': '3/4/4/4/2 = 3.4'}] |
| [83001138](83001138/README.md) | Ashland Town Hall | Ashland | `419972c3-05c9-4b06-8f3d-dda3aee4b6cf` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/4 = 4.0'}] |
| [83001140](83001140/README.md) | First Free Will Baptist Church and Vestry | Ashland | `2e302621-5ac7-4598-ad1d-14fe0cdef975` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/4/4 = 3.8'}] |
| [84000522](84000522/README.md) | St. Mark's Episcopal Church | Ashland | `8f2c548a-a55d-416a-8279-b1bca4bef74f` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/3/3 = 3.6'}] |
| [84000523](84000523/README.md) | Holderness Inn | Holderness | `a21265df-ec9b-48af-9067-7fc31a122a1e` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/2 = 3.0'}, {'label': 'Re-Judge', 'scores': '3/4/4/3/2 = 3.2'}, {'label': 'Re-Judge', 'scores': '3/4/3/3/2 = 3.0'}] |
| [84003194](84003194/README.md) | Hutchins, Jeremiah, Tavern | Bath | `4138c00d-aa54-4526-94d5-12b27aee660d` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/4/4 = 3.8'}] |
| [84003203](84003203/README.md) | Trinity Church | Plymouth | `dce16d6a-f142-4061-b2d4-24b1eab65b82` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/3 = 3.8'}] |
| [85000478](85000478/README.md) | Holderness Free Library | Holderness | `ab158f59-e9fa-4fe3-ac15-a155be75e97c` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/3/4 = 3.6'}] |
| [85002780](85002780/README.md) | Brick Store | Bath | `b7b8c09f-0a8b-4e4b-82a1-c2cf532f09b6` | held | HELD | [{'label': 'Final', 'scores': '3/4/4/4/2 = 3.4'}, {'label': 'Re-Judge', 'scores': '3/4/4/4/2 = 3.4'}, {'label': 'Re-Judge', 'scores': '3/4/4/4/2 = 3.4'}] |
| [86002251](86002251/README.md) | US Post Office and Courthouse--Littleton Main | Littleton | `d3c6d7b7-34fc-4604-b39c-e8c260de61df` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/2 = 3.0'}, {'label': 'Re-Judge', 'scores': '4/4/4/3/2 = 3.4'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/2 = 3.6'}] |
| [88001434](88001434/README.md) | Minot--Sleeper Library | Bristol | `3e12da71-3c71-4c64-b87f-61938396b47c` | held | HELD | [{'label': 'Final', 'scores': '4/4/3/4/2 = 3.4'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/2 = 3.6'}] |
| [91001757](91001757/README.md) | Sawyer--Medlicott House | Piermont | `5836f641-606a-42e4-aca6-238e87b54459` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.6'}] |
| [92000156](92000156/README.md) | Carr, Daniel, House | Haverhill | `306f4025-d33a-46c7-9874-b4ceb0e2aacd` | finished | PASS | [{'label': 'Final', 'scores': '4/5/4/4/4 = 4.2'}] |
| [97000371](97000371/README.md) | Hanover Town Library | Hanover | `4a5bd5fc-d2f4-4b09-9e87-7f8bcec02e42` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/3 = 3.8'}] |

## Census refs without a sculpt script yet

- 01000630 Piermont Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 02000639 Spring Hill Farm — status unmatched, held: tier B recorded (tranche-notes grafton-0, no tier stated): nearest candidates 259.2m score 30 (118.1m2, polygon-overlap) / 297.9m+, no convergence for Spring Hill Farm, 263 Meriden Rd
- 10000186 Enfield Village Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100004085 Camp Mowglis — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100005159 Lyme-East Thetford Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 12000507 True Farm — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 13000154 Camp Ossipee — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 13000283 The Epic of American Civilization Murals — status unmatched, held: object: tier S, never forced into a building footprint
- 13000382 Rockywold--Deephaven Camps — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 14000843 Shepard Hill Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 15000669 Owls Head — status unmatched, held: tier B recorded (tranche-notes grafton-0, no tier stated): nearest candidate 50.6m score 30 (135.0m2) just over 50m, next 175.6m+, no name/size convergence for Owls Head, 289 W. Shore Rd.
- 16000644 Chocorua Island Chapel — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 73000163 Canaan Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 75002171 Bedell Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 76000125 Bath Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 76000127 Swiftwater Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 77000091 Haverhill--Bath Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 77000163 Orford Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79000198 Enfield Shaker Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79000317 Ashland Gristmill and Dam — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83001139 Central Square Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84003197 Rocks Estate — status unmatched, held: tier C (tranche-notes grafton-3): no candidate footprint within 300m of NRHP point; Rocks Estate complex (20 contributing buildings) principal building not identifiable off US 302
- 85000477 Dorchester Common Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85000492 Hebron Village Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85001197 Centre Village Meeting House — status unmatched, held: tier C (tranche-notes grafton-3): no candidate footprint within 300m of NRHP point; Centre Village Meeting House footprint absent/not identifiable off NH 4A
- 85002190 Stone Arch Underpass — status unmatched, held: structure: tier S, never forced into a building footprint
- 85002778 Hewitt House — status unmatched, held: tier B (tranche-notes grafton-3): nearest candidates 31.3m score 8.7 (131.8m2) / 36.9m score 3.1 (43.6m2), no size/name convergence for Hewitt House, US 4
- 86000343 Plymouth Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86000782 Colburn Park Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86002171 North Holderness Freewill Baptist Church--Holderness Historical Society Building — status unmatched, held: tier C (tranche-notes grafton-3): nearest candidates 169.4-246.3m score 0, no defensible church/historical-society footprint on Owl Brook Rd.
- 86003381 Lyme Center Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87001415 Haverhill Corner Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88001435 Lyme Common Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 89000448 Webster Estate — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97000372 Great Hollow Road Stone Arch Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 97001523 Samuel Morey Memorial Bridge, The — status unmatched, held: structure: tier S, never forced into a building footprint
