# Carroll County, New-Hampshire — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-hampshire-carroll-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 53 · sculpt scripts: 34 · packages built: 34 · package failures: 0 · census refs without sculpt: 19
- Index counts: `{"entries": 53, "finished": 26, "held": 8, "queued": 0, "unmatched": 19, "publishableRefs": 26}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000629](01000629/README.md) | Eastman, William K., House | Conway | `e333b387-e8f4-4bb6-86a7-6f46ab6aa3b4` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/3 = 3.80'}] |
| [03001282](03001282/README.md) | North Conway 5 and 10 Cent Store | North Conway | `5619eb80-9be7-492d-a5cf-8aca8ee5d866` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/4/4 = 3.80'}] |
| [07000550](07000550/README.md) | Wakefield Town Hall and Opera House | Wakefield | `72144f9d-4e71-4899-8659-deb790809e0c` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/4 = 4.00'}] |
| [07000949](07000949/README.md) | Carroll County Court House | Ossipee | `b5bd6b4a-d0ee-4df8-88ba-0f0e4b1bca0a` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/4 = 3.80'}] |
| [100001317](100001317/README.md) | Conway Public Library | Conway | `dfb12ce8-0042-4448-b374-7d873cb2b907` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/3/4/3/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '3/3/4/4/4 = 3.60'}] |
| [100003596](100003596/README.md) | Pickering House | Wolfeboro | `a522e581-1725-4f16-af8c-4375eb9fbe40` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '3/4/4/4/3 = 3.60'}] |
| [100004415](100004415/README.md) | New England Masonic Charitable Institute | Effingham | `06a73938-e264-4c7a-9e01-8dd28f3c1b2d` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '3/4/4/4/3 = 3.60'}] |
| [100007349](100007349/README.md) | Union Railroad Station and Freight Shed | Wakefield | `956578ee-54d5-467b-a7a2-fbfd9d6c13b1` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/3/4/3/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/3/4/3/3 = 3.40'}] |
| [12000502](12000502/README.md) | Beede Farm | Sandwich | `55b7fa19-9bce-4bf2-84c6-e54355691f3e` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/4/4 = 3.60'}] |
| [15000664](15000664/README.md) | Bartlett Roundhouse | Bartlett | `1ef36af5-7ba6-4042-8319-fbafcebe9f47` | finished | PASS | [{'label': 'Final', 'scores': '2/4/3/4/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/3/4/4 = 3.80'}] |
| [71000048](71000048/README.md) | Joy Farm | Silver Lake | `d7198957-278f-4a33-b83c-e363dbd60f03` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/3/4/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '3/3/4/4/3 = 3.40'}] |
| [79000195](79000195/README.md) | Windermere | Moultonborough | `4df019e7-67b4-4583-8092-614055070658` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/4/4/4/2 = 3.40'}] |
| [80000269](80000269/README.md) | Cook Memorial Library | Tamworth | `a915ebb8-ff93-4478-b96c-412448081a78` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/3/4/4/3 = 3.60'}] |
| [80000271](80000271/README.md) | Madison School, District No. 1 | Madison | `85726437-e45c-48c6-843f-fc268cc6e5db` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
| [80000272](80000272/README.md) | Swallow Boathouse | Moultonborough | `ac374b0f-573a-4dc3-bdbd-19edc937b662` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}, {'label': 'Re-Judge', 'scores': '4/3/4/3/2 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/3/4/3/2 = 3.20'}] |
| [80000273](80000273/README.md) | Town Hall | Center Sandwich | `9124bb17-320f-4a56-b9bc-f6dd624d51af` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/4 = 3.80'}] |
| [80000274](80000274/README.md) | White Meetinghouse | Eaton Center | `a37b2bbd-d5cf-479a-9b57-226b6d15c987` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
| [82001668](82001668/README.md) | Freese's Tavern | Moultonborough | `f3a127a5-6699-4001-84de-ddc4ad139037` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/4/4/4/3 = 3.60'}] |
| [82001669](82001669/README.md) | Union Church | South Wolfeboro | `bf1bbcb6-581f-4072-b2dc-c683681e3c7b` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/4/2 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/2 = 3.60'}] |
| [82004994](82004994/README.md) | Eastern Slope Inn | North Conway | `36aa830c-d481-4cc9-a6c5-aaffd8a934e1` | finished | PASS | [{'label': 'Final', 'scores': '3/4/4/3/4 = 3.60'}] |
| [83001129](83001129/README.md) | Brewster Memorial Hall | Wolfeboro | `099547f2-452e-49c7-bfdd-bd9a0148145b` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/3 = 3.80'}] |
| [83001131](83001131/README.md) | Hansen's Annex | Center Sandwich | `d5a6a818-e8ed-445b-bbb0-7716c621b494` | held | HELD | [{'label': 'Final', 'scores': '2/3/3/4/2 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/4/2 = 3.00'}] |
| [83001132](83001132/README.md) | Wakefield Public Library | Wakefield | `e1fee1a6-22cd-4a54-9fbb-8033e14c9577` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/4/4 = 3.60'}] |
| [83001133](83001133/README.md) | Wakefield House | Wakefield | `85c611ec-f263-4c29-a0a9-9f969f331e0c` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/3 = 3.80'}] |
| [85001189](85001189/README.md) | Brookfield Town Hall | Brookfield | `b40a2ed7-d3e9-45e1-9f7d-3c5340e741b6` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
| [86002792](86002792/README.md) | Jewell, Bradbury, House | Sandwich | `136708d1-381b-4165-86f6-b8fce8c15501` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/3/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/4/4/3/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '3/4/4/4/3 = 3.60'}] |
| [86003416](86003416/README.md) | Russell--Colbath House | Albany | `419b242c-881b-4a52-9590-d990de696408` | finished | PASS | [{'label': 'Final', 'scores': '4/2/3/3/4 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/4/3/3/4 = 3.60'}] |
| [89002055](89002055/README.md) | Union Hotel | Wakefield | `76dc7ae1-cc7e-4ca2-9b8e-f80b77786d5b` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/4/3/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/4/4/3/3 = 3.40'}] |
| [89002057](89002057/README.md) | Moultonborough Town House | Moultonborough | `ee57f047-afde-488f-88ab-9dae96e866c9` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
| [90001848](90001848/README.md) | Eagle Mountain House | Jackson | `6cad9981-63a5-46fa-b4c0-cf6cf0619167` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '3/4/4/4/4 = 3.80'}] |
| [95000680](95000680/README.md) | Early Settlers Meeting House | Leighton Corner | `4431c4b7-39b7-4107-af0f-1b17e95ae696` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/4 = 3.80'}] |
| [96000616](96000616/README.md) | Remick, Capt. Enoch, House | Tamworth | `e812f522-7658-42bc-9297-ed59e1bbccf0` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/4/2 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/4/4/4/2 = 3.40'}] |
| [97000505](97000505/README.md) | Tuftonboro United Methodist Church | Tuftonboro | `11d1d1b2-7088-4d25-9800-5d9e29e1f375` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/4/4 = 3.80'}] |
| [98000690](98000690/README.md) | Libby Museum | Wolfeboro | `37eec5be-8eaa-4192-b6f4-9ca240d565a1` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/4 = 3.60'}] |

## Census refs without a sculpt script yet

- 03000110 Jackson Falls National Register Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 05000569 Chocorua Lake Basin Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100002642 Lucknow — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100009636 Bald Peak Colony Club — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100011375 Lucknow — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79003792 North Conway Depot and Railroad Yard — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80000270 District No. 2 Schoolhouse — status unmatched, held: tier B/C in tranche-notes carroll-1, recorded B: nearest candidates 204.6-286.6m score 0, no convergence for District No. 2 Schoolhouse on NH 153
- 83001130 Durgin Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 83003997 Center Sandwich Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84002518 First Free Will Baptist Church — status unmatched, held: tier C (tranche-notes carroll-2): nearest candidates 130.4-257.0m score 0, no defensible church footprint on Granite Rd
- 84002519 St. John's Church, Rectory, and Parish Hall — status unmatched, held: tier B (tranche-notes carroll-2): nearest candidate 30.5m score 9.5 (175.4m2) with next candidates 266.9m+, no size/name convergence for church+rectory+parish hall complex
- 84002521 Wakefield Village Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84002558 Whittier Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 84002564 Wolfeboro Centre Community Church — status unmatched, held: tier B (tranche-notes carroll-2): nearest candidate 27.8m score 12.2 is 535.4m2 unnamed outline, no name/size convergence for community church
- 85000475 Cotton Mountain Community Church — status unmatched, held: tier C (tranche-notes carroll-2): nearest candidates 97.4-165.1m score 0, no defensible church footprint on Stoneham Rd
- 85002162 Lord's Hill Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86001230 North Sandwich Meeting House — status unmatched, held: tier B (tranche-notes carroll-3): nearest candidate 59.9m score 0 (244.2m2), rest 136.4m+, no convergence for meeting house
- 86003380 Lower Corner Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 91000218 Abenaki Indian Shop and Camp — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
