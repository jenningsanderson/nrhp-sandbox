# Millard County, Utah — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `utah-millard-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 26 · sculpt scripts: 19 · packages built: 19 · package failures: 0 · census refs without sculpt: 7
- Index counts: `{"entries": 26, "finished": 0, "held": 19, "queued": 0, "unmatched": 7, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000962](01000962/README.md) | Robins, Merien, and Rosabelle, House | Scipio | `dc2320aa-da60-4151-8db0-99ed90036141` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/3/4 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/2/3/3/4 = 3.00'}] |
| [05000594](05000594/README.md) | George Hotel | Kanosh | `84705401-fcd2-431e-9d20-d38adb81cdb9` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/3/3 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/2/3/3/2 = 2.60'}] |
| [100000511](100000511/README.md) | Callister, Thomas Clark and Millie, House | Fillmore | `876bcb75-3b29-495d-977e-2a7d29e2b469` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/3/4 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/2/3/3/4 = 3.00'}] |
| [100005544](100005544/README.md) | Scipio Cooperative Mercantile Institution Building | Scipio | `e8459c1b-7962-4162-9db1-93d470d72457` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/2/4 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/2/2/2/4 = 2.60'}] |
| [100006003](100006003/README.md) | Fillmore Armory | Fillmore | `0d954c34-3b30-452d-a3d4-d6a150dc0e78` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/3/4 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/2/2/3/4 = 2.80'}] |
| [10001174](10001174/README.md) | Fillmore American Legion Hall | Fillmore | `06e3551f-2ed8-4b58-8213-c38d582a5559` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/2/3 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/2/3/3/2 = 2.60'}] |
| [14000628](14000628/README.md) | Princess Recreation Hall, The-Lynndyl LDS Meetinghouse | Lynndyl | `6bdc84a4-5e11-4dee-99d8-cede02efd392` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/3/4 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/2/3/3/4 = 3.00'}] |
| [70000625](70000625/README.md) | Utah Territorial Capitol | Fillmore | `e3a94e7b-c9c7-42c1-a7be-0d552d725d60` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/2/2 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2 = 2.80'}] |
| [82004127](82004127/README.md) | Millard Academy | Hinckley | `5e743fec-0d85-4499-90f2-abb37929c9c6` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/3/3 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/2/2/2/2 = 2.20'}] |
| [82004128](82004128/README.md) | Quarnberg, Peter, House | Scipio | `7406f177-1fbb-4bb1-be05-a4806926c97d` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2/2 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/2/3/3/2 = 2.60'}] |
| [83004398](83004398/README.md) | Thuesen-Petersen House | Scipio | `9689af32-890c-483c-8bab-6b7b68fa0c6d` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/3/3/3/4 = 3.40'}] |
| [85000263](85000263/README.md) | Kanosh Tithing Office | Kanosh | `622a74a7-176e-454e-9adc-18d76318592a` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/2/2 = 2.80'}, {'label': 'Re-Judge', 'scores': '4/3/3/3/2 = 3.00'}] |
| [85000276](85000276/README.md) | Meadow Tithing Granary | Meadow | `8b41f435-a2ff-4031-9f6d-1dfa1416c0e5` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/2/2 = 2.20'}, {'label': 'Re-Judge', 'scores': '3/2/3/3/2 = 2.60'}] |
| [85000809](85000809/README.md) | Hinckley High School Gymnasium | Hinckley | `54611610-f85e-411b-8778-f2a9d89f15da` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/3/3 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/2/3/3/2 = 2.60'}] |
| [88002999](88002999/README.md) | Scipio Town Hall | Scipio | `5336e02d-6fa0-43e0-b7f2-65b037497570` | held | HELD | [{'label': 'Final', 'scores': '2/2/2/3/3 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/2/3/3/2 = 2.60'}] |
| [93000414](93000414/README.md) | Partridge, Edward and Elizabeth, House | Fillmore | `3b128b80-038b-4243-999b-4d1b4a535305` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2/2 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2 = 2.80'}] |
| [94001625](94001625/README.md) | Huntsman, Peter and Jessie, House | Fillmore | `af8594a6-267e-429a-823c-7d7b677af6ef` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2/3 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/2/3/2/2 = 2.40'}] |
| [94001629](94001629/README.md) | Van's Hall | Delta | `db5be333-d0c8-470b-91df-ab88de461ccb` | held | HELD | [{'label': 'Final', 'scores': '2/2/2/2/2 = 2.00'}, {'label': 'Re-Judge', 'scores': '2/2/2/2/2 = 2.00'}] |
| [95001431](95001431/README.md) | Deseret Relief Society Hall | Deseret | `0fa09d93-0aca-4f2c-a2d9-17e889123e75` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/2/3/3/2 = 2.60'}] |

## Census refs without a sculpt script yet

- 07000432 Central Utah Relocation Center (Topaz) — status unmatched, held: site: tier S, never forced into a building footprint
- 12000270 Fillmore City Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 70000623 Cove Fort — status unmatched, held: Cove Fort: square fort walls 100ft/18ft high with 12 apartments; nearest candidates 79-86m are small fragments (48.8-198.1m2), no defensible footprint for fort enclosure in Overture candidates. Not sculpted.
- 70000624 Fort Deseret — status unmatched, held: structure: tier S, never forced into a building footprint
- 74001934 Topaz War Relocation Center Site — status unmatched, held: site: tier S, never forced into a building footprint
- 76001819 Gunnison Massacre Site — status unmatched, held: site: tier S, never forced into a building footprint
- 94000267 Desert Experimental Range Station Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
