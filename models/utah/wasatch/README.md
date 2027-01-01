# Wasatch County, Utah — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `utah-wasatch-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 37 · sculpt scripts: 33 · packages built: 33 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 37, "finished": 3, "held": 30, "queued": 0, "unmatched": 4, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [07000667](07000667/README.md) | Wilson House and Farmstead | Midway | `a83de61c-5ad7-4c6a-804e-c416b0a76511` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}, {'label': 'Re-Judge', 'scores': '2/3/3/3/2 = 2.60'}] |
| [100003529](100003529/README.md) | Buehler, John H. and Agnes, House | Midway | `a7a27078-bcb2-4376-835e-8a48ac872379` | held | HELD | [{'label': 'Final', 'scores': '2/3/3/3/2 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/2/3/3/2 = 2.60'}] |
| [100003530](100003530/README.md) | Hancock, Levi and Ellen O'Neil, House | Midway | `5b1d5145-e228-4746-9291-63f3e457d9ff` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [70000633](70000633/README.md) | Wasatch Stake Tabernacle and Heber Amusement Hall | Heber City | `8e9c0b12-1c48-4fec-b548-4e754b18635b` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/3/4/3/3 = 3.40'}] |
| [71000858](71000858/README.md) | Watkins-Coleman House | Midway | `7e89a8c2-11a0-4793-bad6-61bc4fb10ff4` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '3/3/3/4/4 = 3.40'}] |
| [75001832](75001832/README.md) | Hatch, Abram, House | Heber City | `69f518bf-7599-4f4c-b722-fd482a25b739` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/3/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/4/4/3/2 = 3.40'}] |
| [78002705](78002705/README.md) | Crook, John, House | Heber City | `87e4263e-971f-4377-815e-f42c47b6bea4` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/4 = 3.20'}] |
| [78002706](78002706/README.md) | Heber Second Ward Meetinghouse | Heber City | `83d3fbcd-9140-445d-91b3-af2a11e28c38` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/4 = 3.20'}] |
| [79002519](79002519/README.md) | Wasatch Wave Publishing Company Building | Heber City | `2eaad00c-1cef-4aa7-b731-45bf451d3365` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}, {'label': 'Re-Judge', 'scores': '2/3/3/3/2 = 2.60'}] |
| [79002520](79002520/README.md) | Austin-Wherritt House | Heber City | `d745a87d-2c56-4cab-aecc-889dfebb429e` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}, {'label': 'Re-Judge', 'scores': '4/3/4/3/2 = 3.20'}] |
| [80003984](80003984/README.md) | Fisher, David, House | Heber City | `6403a758-3b2f-42e3-b900-b5414b0ccb10` | held | HELD | [{'label': 'Final', 'scores': '2/3/3/3/2 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2 = 2.80'}] |
| [80003985](80003985/README.md) | Murdoch, John, House | Heber City | `5340bf3b-4850-4e8b-a1c5-88fbd0287c34` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [80003986](80003986/README.md) | Wasatch Saloon | Heber City | `fba8584d-432c-4688-a38b-1e5edf24b35c` | held | HELD | [{'label': 'Final', 'scores': '2/3/3/3/2 = 2.60'}, {'label': 'Re-Judge', 'scores': '2/3/3/3/2 = 2.60'}] |
| [80003987](80003987/README.md) | Wootton, Attewall, Jr., House | Midway | `2223045e-5416-443e-bc41-237d021d8d10` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/3/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/3/3/4 = 3.60'}] |
| [85001134](85001134/README.md) | Hewlett, Lester F. and Margaret Stewart, Ranch House | Woodland | `e49f099c-cd90-4ac0-908f-c1176753eb59` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2 = 2.80'}] |
| [85001135](85001135/README.md) | Stewart Ranch Foreman's House | Woodland | `5c06ce1f-01cc-46ae-a4b9-b4bd7dd1d9ee` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/4 = 3.20'}] |
| [85001136](85001136/README.md) | Stewart, Barnard J., Ranch House | Woodland | `eea30fd5-d096-4e50-9bb4-ef75bdbbb4dc` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/3/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/4/3/2 = 3.00'}] |
| [85001137](85001137/README.md) | Stewart, Charles B., Ranch House | Woodland | `1bdfafae-4fd2-4781-84ed-11425e5eb80f` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/3/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/3/3/4 = 3.60'}] |
| [85001138](85001138/README.md) | Stewart, Samuel W., Ranch House | Woodland | `9fb93e69-912b-4046-8a6e-c0b5db960b63` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [85001139](85001139/README.md) | Stewart-Hewlett Ranch Dairy Barn | Woodland | `38655e90-8e49-46ea-8d5d-509f083d2db6` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/3/3/3/2 = 3.00'}] |
| [85001140](85001140/README.md) | White, Ethelbert and Stewart, William M., Ranch House | Woodland | `4f286b9a-ccbc-4eda-99d5-18553fbf9d42` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/2/3/2 = 2.60'}] |
| [85001392](85001392/README.md) | Blackley, George, House | Heber City | `292e964f-60dd-41c4-9ca6-4166d0c85734` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/4/3/3 = 3.20'}] |
| [86001357](86001357/README.md) | Bonner, George, Jr., House | Midway | `711bf84f-90ac-4877-9355-f86493a673dd` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [86001359](86001359/README.md) | Bonner, George, Sr., House | Midway | `24c64194-641c-469a-8c8a-c367b7776a79` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}, {'label': 'Re-Judge', 'scores': '4/3/4/3/2 = 3.20'}] |
| [86001361](86001361/README.md) | Bonner, William, House | Midway | `c47f9df3-b4e3-40a0-97d9-d9cac4791d1d` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/4/3/3/3 = 3.20'}] |
| [86001362](86001362/README.md) | Coleman, William, House | Midway | `d2b36d82-31f4-4856-a8c7-5f01e4f51b2e` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [86001364](86001364/README.md) | Watkins, John and Margaret, House | Midway | `709ed2c1-f829-4141-bf74-dba10b358b53` | held | HELD | [{'label': 'Final', 'scores': '4/4/3/3/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/3/3/3 = 3.40'}] |
| [87000701](87000701/README.md) | Murdock, Joseph S., House | Heber City | `b2453dcd-f1c2-4850-ba07-be21a91af615` | held | HELD | [{'label': 'Final', 'scores': '2/3/3/3/4 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/4 = 3.20'}] |
| [88001182](88001182/README.md) | Huber, John, House and Creamery | Midway | `76964e58-a793-45ab-8db3-15fc318f0c25` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2 = 2.80'}] |
| [92001691](92001691/README.md) | Schneitter Hotel | Midway | `cc22e66d-f40f-4bd5-9bfd-587c6f7d219c` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2 = 2.80'}] |
| [94000534](94000534/README.md) | Burgener--Boss Farmstead | Midway | `b0fe5b68-d1dd-468b-868e-c51118e81a06` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/4/2 = 3.00'}] |
| [95000981](95000981/README.md) | Midway Social Hall | Midway | `25c84a6b-8263-463c-9820-513725cb5f2c` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/4 = 3.20'}] |
| [96001170](96001170/README.md) | Clyde, James William, House | Heber City | `0d548ee1-3c85-4a8f-91b4-be86b173c666` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/3/4/3/4 = 3.60'}] |

## Census refs without a sculpt script yet

- 89000279 Snake Creek Hydroelectric Power Plant Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94001347 Midway Town Hall — status unmatched, held: Midway Town Hall is a 17,000 sq ft 2.5-story central-block-and-wings building (Section 7); nearest candidates are split small traces east (176 m2 at 31.2 m, 115 m2 at 34.7 m) and largest candidate 359 m2 at 56.7 m west, none size/form-convergent with central block + identical wings. No defensible single footprint.
- 95000414 Crook, Heber and Matilda, House and Lake Creek Schoolhouse — status unmatched, held: House + Lake Creek Schoolhouse pair (schoolhouse 100 ft west of house); NRHP point is rounded (40.500000) and nearest candidate is 140.6 m away, south cluster candidates 152/119/72 m2 at 157-185 m show no clear house/schoolhouse pair convergence. No defensible footprint.
- 99000216 Clotworthy--McMillan House — status unmatched, held: Demolished: Text PDF includes 'Historic home demolished in Heber City' report; nearest candidate 3261 m2 merged block at 35.7 m, house-sized candidates are Clyde House traces 103-112 m south. No extant footprint to sculpt.
