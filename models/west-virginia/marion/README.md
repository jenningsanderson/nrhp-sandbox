# Marion County, West-Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-marion-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 23 · sculpt scripts: 7 · packages built: 7 · package failures: 0 · census refs without sculpt: 16
- Index counts: `{"entries": 23, "finished": 3, "held": 4, "queued": 1, "unmatched": 15, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01001331](01001331/README.md) | Wilson School | Mannington | `546a8f1a-3f34-4a2d-9efe-78d4633ae8b0` | finished | PASS | [{'label': 'Final', 'scores': 'massing/roof 3.0, openings/bays 2.5, features 2.5, materials/color 3.5, footprint fit 3.5 (mean 3.00)'}, {'label': 'Final', 'scores': '3.0/2.5/2.5/3.5/3.5 = 3.00'}, {'label': 'Final', 'scores': '3.5/3.0/3.5/3.5/3.5 = 3.40'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [15000188](15000188/README.md) | Dunbar School | Fairmont | `7509758c-c9af-49b5-915c-0840205a6290` | finished | PASS | [{'label': 'Final', 'scores': 'massing/roof 3.0, openings/bays 2.5, features 2.0, materials/color 3.5, footprint fit 3.0 (mean 2.80)'}, {'label': 'Final', 'scores': '3.0/2.5/2.0/3.5/3.0 = 2.80'}, {'label': 'Final', 'scores': '3.5/3.0/3.0/3.5/3.5 = 3.30'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [79003149](79003149/README.md) | Marion County Courthouse and Sheriff's House | Fairmont | `02c6d325-e3eb-4c83-a14b-a24706260eba` | held | HELD | [{'label': 'Final', 'scores': 'massing/roof 2.5, openings/bays 3.0, features 2.5, materials/color 3.0, footprint fit 2.5 (mean 2.70)'}, {'label': 'Final', 'scores': '2.5/3.0/2.5/3.0/2.5 = 2.70'}, {'label': 'Final', 'scores': '2.5/3.0/3.0/3.0/2.5 = 2.80'}, {'label': 'Final', 'scores': '3.0/3.0/3.0/3.0/2.5 = 2.90'}] |
| [82004326](82004326/README.md) | High Gate | Fairmont | `766c6afb-02cb-4721-bbb0-422363e0652c` | held | HELD | [{'label': 'Final', 'scores': 'massing/roof 2.0, openings/bays 2.5, features 2.0, materials/color 2.5, footprint fit 2.0 (mean 2.20)'}, {'label': 'Final', 'scores': '2.0/2.5/2.0/2.5/2.0 = 2.20'}, {'label': 'Final', 'scores': '3.5/3.0/3.5/3.0/2.5 = 3.10'}, {'label': 'Final', 'scores': '3.5/3.0/3.5/3.5/2.5 = 3.20'}] |
| [93000218](93000218/README.md) | Masonic Temple | Fairmont | `cb66aa5e-5cbb-4c06-82ce-e5111e825f4a` | held | HELD | [{'label': 'Final', 'scores': 'massing/roof 3.0, openings/bays 2.5, features 2.0, materials/color 3.0, footprint fit 3.0 (mean 2.70)'}, {'label': 'Final', 'scores': '3.0/2.5/2.0/3.0/3.0 = 2.70'}, {'label': 'Final', 'scores': '3.0/3.0/2.5/3.0/3.0 = 2.90'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.0 = 3.40'}] |
| [94000216](94000216/README.md) | Fairmont Normal School Administration Building | Fairmont | `ef0c6d53-a7ff-4b3a-81bd-a7eba37699cf` | held | HELD | [{'label': 'Final', 'scores': 'massing/roof 3.0, openings/bays 2.0, features 3.0, materials/color 3.0, footprint fit 2.0 (mean 2.60)'}, {'label': 'Final', 'scores': '3.0/2.0/3.0/3.0/2.0 = 2.60'}, {'label': 'Final', 'scores': '3.0/3.5/3.5/3.5/2.5 = 3.20'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [95000874](95000874/README.md) | Jacobs--Hutchinson Block | Fairmont | `821a9d92-a0e2-41de-8f63-5d8ba4289f70` | finished | PASS | [{'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 2.5, features 2.5, materials/color 3.0, footprint fit 3.5 (mean 3.00)'}, {'label': 'Final', 'scores': '3.5/2.5/2.5/3.0/3.5 = 3.00'}, {'label': 'Final', 'scores': '3.5/3.5/3.0/3.5/3.5 = 3.40'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |

## Census refs without a sculpt script yet

- 01001330 Fleming--Watson Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 02000254 Fairmont Senior High School — status unmatched, held: no defensible footprint: nearest candidate 188.4m score 30.0
- 03000348 Morgan, George Pinkney, House — status unmatched, held: no defensible footprint: nearest candidate 11.5m score 28.5
- 04000305 Woodlawn Cemetery — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 06000653 Colonial Apartments — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 100009141 Mount Zion Baptist Church — status unmatched, held: no defensible footprint: nearest candidate 34.5m score 30.5
- 100010183 Amos Farmstead Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 13000263 Miller, Thomas C., Public School — status unmatched, held: no defensible footprint: nearest candidate 21.2m score 18.8
- 73001921 Barrackville Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 79002587 Fleming, Thomas W., House — status unmatched, held: no defensible footprint: nearest candidate 18.7m score 21.3
- 79002588 Prickett, Jacob, Jr., Log House — status unmatched, held: no defensible footprint: nearest candidate 483.5m score 0.0
- 85001548 Hamilton Round Barn — status unmatched, held: no defensible footprint: nearest candidate 11.4m score 28.6
- 88001461 Shaw House — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 91001734 High Level Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 95001008 Fairmont Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 95001313 Mannington Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
