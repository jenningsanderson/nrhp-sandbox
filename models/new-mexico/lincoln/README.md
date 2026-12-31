# Lincoln County, New-Mexico — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-mexico-lincoln-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 18 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 13
- Index counts: `{"entries": 18, "finished": 2, "held": 3, "queued": 0, "unmatched": 13, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03000995](03000995/README.md) | Carrizozo Woman's Club | Carrizozo | `0655b5b0-1a8c-408a-8059-fbba1907ce18` | held | HELD | [{'label': 'Final', 'scores': '2/2.5/3/3/2.5 = 2.60'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/2.5 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [05000204](05000204/README.md) | Paden's Drug Store | Carrizozo | `5a2c759e-ba18-4665-91e5-e74c25e3e5bc` | held | HELD | [{'label': 'Final', 'scores': '2.5/2/2/3/3.5 = 2.60'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3 = 3.40'}] |
| [83001622](83001622/README.md) | New Mexico Military Institute Summer Camp, Main Building | Ruidoso | `13cdb790-1fb0-4b32-8b5b-9b60e8b91b72` | held | HELD | [{'label': 'Final', 'scores': '1.5/2/2/2.5/2 = 2.00'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [83001623](83001623/README.md) | Jicarilla Schoolhouse | Jicarilla | `6b42dce2-a11a-4da7-ad31-80ad174d7c82` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/2.5/4 = 3.30'}, {'label': 'Re-Judge', 'scores': '4/2.5/3/3.5/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/3.5/3.5/3.5/4 = 3.70'}] |
| [87002483](87002483/README.md) | Monjeau Lookout | Villa Madonna | `487c6252-f880-4c9e-946d-341297d7263c` | finished | PASS | [{'label': 'Final', 'scores': '3/2.5/3/2/3.5 = 2.80'}, {'label': 'Re-Judge', 'scores': '3.5/2.5/3/3/3.5 = 3.10'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |

## Census refs without a sculpt script yet

- 100011368 Hurd, Peter and Henriette Wyeth, House — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100011946 Mesa Ranger Station Barn, Lincoln County, New Mexico — status unmatched, held: queued rematch: no candidates; text+photos not digitized
- 13000768 Old Dowlin Mill — status unmatched, held: queued rematch: no candidates; NRHP point plainly wrong vs Ruidoso address
- 14001015 Hurd, Peter and Henriette Wyeth, House — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 16000550 Carrizozo Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000477 Lincoln Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 70000403 White Oaks Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 73001142 Fort Stanton — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79001540 El Paso And Southwestern Railway Water Supply System — status unmatched, held: site: tier S, never forced into a building footprint
- 87002485 Ruidoso Lookout Tower — status unmatched, held: structure: tier S, never forced into a building footprint
- 95001014 Hopeful Lode — status unmatched, held: site: tier S, never forced into a building footprint
- 95001478 Aguayo Family Homestead — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 99001679 Fort Stanton Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
