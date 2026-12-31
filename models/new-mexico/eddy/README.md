# Eddy County, New-Mexico — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-mexico-eddy-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 24 · sculpt scripts: 15 · packages built: 15 · package failures: 0 · census refs without sculpt: 9
- Index counts: `{"entries": 24, "finished": 6, "held": 9, "queued": 0, "unmatched": 9, "publishableRefs": 6}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02001111](02001111/README.md) | Tansill, Rober Weems and Mary E., House | Carlsbad | `59ccd25d-5e20-4e4f-81a2-3d11e990fd49` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3/3/4/3 = 3.30'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4/3 = 3.50'}] |
| [03000418](03000418/README.md) | Armandine | Carlsbad | `813437c8-eabb-47f2-8858-43bb88f39f6e` | held | HELD | [{'label': 'Final', 'scores': '3/2.5/2.5/3.5/3 = 2.90'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/3 = 3.30'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/3 = 3.30'}] |
| [76001196](76001196/README.md) | First National Bank of Eddy | Carlsbad | `24c60abe-944d-408d-bc2a-7253f7e38580` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3/3.5/3.5 = 3.30'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3/3.5 = 3.40'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/3.5 = 3.40'}] |
| [84002891](84002891/README.md) | Acord, John, House | Artesia | `d52aede5-8c8d-40a3-a6ae-3d882f7ebbf1` | held | HELD | [{'label': 'Final', 'scores': '3.5/2.5/2.5/3.5/3.5 = 3.10'}, {'label': 'Re-Judge', 'scores': '3.5/3/3/3.5/3.5 = 3.30'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/3.5 = 3.40'}] |
| [84002894](84002894/README.md) | Atkeson, Willie D., House | Artesia | `7085f4cd-d042-49ba-85e8-8a94dcee65fb` | held | HELD | [{'label': 'Final', 'scores': '3/2.5/2.5/3.5/2.5 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/3.5/2.5 = 3.00'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [84002898](84002898/README.md) | Baskin, William, House | Artesia | `b42e6f81-b484-4516-8d64-6a6ef80eefab` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3/2.5/3.5/3.5 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [84002924](84002924/README.md) | Gesler, Edward R., House | Artesia | `4dfde34c-f94f-4976-983d-25ad4fae2549` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/3.5/4 = 3.50'}] |
| [84002925](84002925/README.md) | Hodges-Runyan-Brainard House | Artesia | `80cfff1b-691c-455a-b633-c72665062a58` | finished | PASS | [{'label': 'Final', 'scores': '4/3.5/3/4/4 = 3.70'}] |
| [84002926](84002926/README.md) | Hodges-Sipple House | Artesia | `ecab5335-ebef-408c-b502-f79006fc311b` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3/3/4/3.5 = 3.40'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/4/3.5 = 3.50'}] |
| [84002928](84002928/README.md) | Lukins, F. L., House | Artesia | `d75786d1-efd7-469b-9612-d343ae9e653f` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/2.5/3.5/3 = 3.10'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3/3.5/3 = 3.30'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3/3 = 3.30'}] |
| [84002930](84002930/README.md) | Mauldin-Hall House | Artesia | `316384b2-db31-45f6-b7ad-05a102fa89d8` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3/3/3.5/3.5 = 3.30'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/3.5 = 3.40'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [84002932](84002932/README.md) | Moore-Ward Cobblestone House | Artesia | `77fd4da5-c433-4e4a-a8bf-d4699dee734a` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3/2.5/2.5 = 2.90'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3/3/2.5 = 3.10'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/2.5 = 3.20'}] |
| [84002936](84002936/README.md) | Ross, Dr. Robert M., House | Artesia | `90062054-b29f-481e-9ff5-f783906923b9` | held | HELD | [{'label': 'Final', 'scores': '3/3/2.5/4/2.5 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3.5/3/4/2.5 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3/4/2.5 = 3.30'}] |
| [84002939](84002939/README.md) | Robert, Sallie Chisum, House | Artesia | `2e2236ce-d32c-4afd-8f96-69088a97bdc7` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3.5/3.5 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/3.5 = 3.40'}, {'label': 'Re-Judge', 'scores': '3.5/3/3/3.5/3.5 = 3.30'}] |
| [90000599](90000599/README.md) | Baskin Building | Artesia | `97e25b1c-4705-42d6-9aa9-a53c829aeb20` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3/3.5/2 = 3.10'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2 = 3.20'}] |

## Census refs without a sculpt script yet

- 09001267 Artesia Residential Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 14000012 Caverns, The, Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000476 Carlsbad Irrigation District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88001130 Rattlesnake Springs Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88001173 Caverns, The, Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 93001418 Picnic Shelter--Sitting Bull Falls Recreation Area — status unmatched, held: structure: tier S, never forced into a building footprint
- 93001419 Group Picnic Shelter--Sitting Bull Falls Recreation Area — status unmatched, held: site: tier S, never forced into a building footprint
- 93001420 Dam--Sitting Bull Falls Recreation Area — status unmatched, held: site: tier S, never forced into a building footprint
- 99001171 Abo Elementary School and Fallout Shelter — status unmatched, held: queued rematch: zero candidates; mostly subterranean fallout shelter; footprint search queued
