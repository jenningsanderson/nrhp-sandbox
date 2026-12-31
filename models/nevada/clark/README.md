# Clark County, Nevada — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `nevada-clark-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 48 · sculpt scripts: 19 · packages built: 19 · package failures: 0 · census refs without sculpt: 29
- Index counts: `{"entries": 48, "finished": 8, "held": 11, "queued": 0, "unmatched": 29, "publishableRefs": 8}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02000819](02000819/README.md) | LDS Moapa Stake Office Building | Overton | `10d92500-4a2e-4844-9803-7691292213e4` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/4/5 = 3.90'}] |
| [100009944](100009944/README.md) | Leroy and Carrie Christensen House | Las Vegas | `b57b48ae-0efb-4216-8581-f68dcb59853e` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3/3.5/3.5/4.5 = 3.60'}] |
| [100010949](100010949/README.md) | LULAC Multi-Purpose Senior Center | Las Vegas | `80e77dc0-015c-4ac1-93e1-0e244793a61a` | held | HELD | [{'label': 'Final', 'scores': '3/2.5/2.5/3.5/4 = 3.10'}, {'label': 'Re-Judge', 'scores': '3/3/3/3.5/4 = 3.30'}] |
| [11001086](11001086/README.md) | Morelli House | Las Vegas | `7da751d6-945b-4612-863d-e6d709cfad5b` | held | HELD | [{'label': 'Final', 'scores': '3.5/2.5/2.5/3.5/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3.5/3/3/3/3 = 3.10'}] |
| [15000009](15000009/README.md) | Harrison's Guest House | Las Vegas | `740bb43b-1abe-4bd7-9334-ab61cb5eed3b` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3/3/3.5/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/4 = 3.50'}] |
| [72000764](72000764/README.md) | Las Vegas Mormon Fort | Las Vegas | `930e589b-b992-463a-b295-e219ddc1cad2` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3/3.5/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/3 = 3.30'}] |
| [79001460](79001460/README.md) | Las Vegas Grammar School | Las Vegas | `dccc8488-2b0d-4f61-8fe9-dbf1e6c7ea18` | held | HELD | [{'label': 'Final', 'scores': '3.5/2.5/3/3.5/4 = 3.30'}, {'label': 'Re-Judge', 'scores': '3.5/3/3/3.5/4 = 3.40'}] |
| [81000383](81000383/README.md) | Tule Springs Ranch | Las Vegas | `9a77cc8e-bc60-44f2-9c66-0f4b12412c8f` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3.5/3.5 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/3/3.5/3.5/3.5 = 3.30'}] |
| [83001108](83001108/README.md) | U.S. Post Office and Courthouse | Las Vegas | `4e290206-f322-4cc9-9d3c-b62de4db0fe8` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/3.5/4 = 3.30'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/4 = 3.50'}] |
| [86002293](86002293/README.md) | Las Vegas High School Academic Building and Gymnasium | Las Vegas | `fb70e0ed-c6b6-4856-b55d-83f71f02757c` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.5/2.5/3.5/4.5 = 3.10'}, {'label': 'Re-Judge', 'scores': '3/3/3/3.5/4.5 = 3.40'}] |
| [87000077](87000077/README.md) | Smith, Jay Dayton, House | Las Vegas | `8bc02082-1267-42a2-9856-af2c5bae7940` | held | HELD | [{'label': 'Final', 'scores': '3/2.5/3/3.5/2 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/3.5/2 = 2.90'}] |
| [91001527](91001527/README.md) | Desert Valley Museum | Mesquite | `d8fbed5a-9be8-4bc8-a39a-96d1e6c6ea80` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3/3/3.5/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/4 = 3.50'}] |
| [91001652](91001652/README.md) | Hunt, Parley, House | Bunkerville | `7aa789e1-8609-48e5-a459-41a059bc332a` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3/3/3.5/4.5 = 3.50'}] |
| [91001653](91001653/README.md) | Leavitt, Thomas, House | Bunkerville | `680ee169-5f21-4428-bf81-4befcc2fa187` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3/3.5/3.5/3.5 = 3.40'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [92000118](92000118/README.md) | Overton Gymnasium | Overton | `d37297aa-f93d-4283-b712-491dce1c2b96` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3.5/2 = 2.90'}, {'label': 'Re-Judge', 'scores': '3/3/3.5/3.5/2 = 3.00'}] |
| [92000120](92000120/README.md) | Washington School | North Las Vegas | `5ae2c6b9-c172-46d4-9d7d-4b3bfc4a69c3` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3/3.5/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3/3/3.5/3 = 3.20'}] |
| [92000121](92000121/README.md) | Goodsprings Schoolhouse | Goodsprings | `83383be0-c194-4ea7-bf68-cca3cdc44411` | held | HELD | [{'label': 'Final', 'scores': '2.5/3/2.5/3.5/3.5 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/3.5/3.5 = 3.20'}] |
| [93000686](93000686/README.md) | Huntridge Theater | Las Vegas | `7c35af4c-e376-47cb-bced-2407d02078a2` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3/3.5/3.5/4 = 3.50'}] |
| [96000126](96000126/README.md) | Boulder Dam Park Museum | Overton | `b0d01528-93e9-4f2c-a780-ae0034354d9f` | held | HELD | [{'label': 'Final', 'scores': '3/2.5/2.5/3.5/3.5 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/3.5/3.5 = 3.20'}] |

## Census refs without a sculpt script yet

- 01000863 Spanish Trail, Old,--Mormon Road Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 03000412 John S. Park Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 03001509 Clark Avenue Railroad Underpass — status unmatched, held: structure: tier S, never forced into a building footprint
- 04001529 St. Thomas Memorial Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 06001060 Woodlawn Cemetery — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 08000229 Spanish Trail, Old,--Mormon Road Historic District (Boundary Increase) — status unmatched, held: site: tier S, never forced into a building footprint
- 08001392 Walking Box Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 09000284 "Welcome to Fabulous Las Vegas" Sign, The — status unmatched, held: object: tier S, never forced into a building footprint
- 09000846 Berkley Square — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100007431 Las Vegas High School Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 13000010 El Cortez Hotel and Casino — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74001143 Mormon Well Spring — status unmatched, held: site: tier S, never forced into a building footprint
- 74001144 Potosi — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 75001106 Hidden Forest Cabin — status unmatched, held: no candidate footprint within 300m of NRHP point
- 75001107 Kyle Ranch — status unmatched, held: no defensible footprint: nearest candidate 22.4m score 47.6
- 78003379 Las Vegas Mormon Fort (Boundary Increase) — status unmatched, held: no defensible footprint: nearest candidate 12.2m score 52.8
- 81000382 Hoover Dam — status unmatched, held: structure: tier S, never forced into a building footprint
- 82003210 Boulder Dam Hotel — status unmatched, held: no defensible footprint: nearest candidate 270.6m score 14.1
- 82003211 Old Boulder City Hospital — status unmatched, held: no defensible footprint: nearest candidate 270.6m score 18.1
- 83001107 Boulder City Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86000587 Willow Beach Gauging Station — status unmatched, held: structure: tier S, never forced into a building footprint
- 87001622 Railroad Cottage Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88000549 Las Vegas Grammar School — status unmatched, held: no defensible footprint: nearest candidate 262.8m score 39.0
- 90002204 Las Vegas High School Neighborhood Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92000119 Mesquite High School Gymnasium — status unmatched, held: no defensible footprint: nearest candidate 199.8m score 0.0
- 92001161 Little Church of the West — status unmatched, held: no defensible footprint: nearest candidate 0.0m score 80.0
- 92001701 Moulin Rouge Hotel — status unmatched, held: demolished after fires 2010/2017; no extant building
- 94000552 Green Shack — status unmatched, held: demolished c.2005; top candidate is a different motel
- 96001561 Camp Lee Canyon — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
