# Kauai County, Hawaii — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `hawaii-kauai-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 38 · sculpt scripts: 16 · packages built: 16 · package failures: 0 · census refs without sculpt: 22
- Index counts: `{"entries": 38, "finished": 7, "held": 9, "queued": 1, "unmatched": 21, "publishableRefs": 7}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100004288](100004288/README.md) | Sueoka Market | Koloa | `8d846e7d-ed6c-43fb-9930-2314d3846d78` | finished | PASS | [{'label': 'Final', 'scores': '3/2.5/2.5/3/4 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/3.5/3.5/3/4 = 3.60'}] |
| [78001026](78001026/README.md) | Bishop National Bank of Hawaii | Waimea | `02059ded-9fea-4344-aa65-171f1fc492f3` | held | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3/4/4.5 = 3.70'}] |
| [78001027](78001027/README.md) | Gulick-Rowell House | Waimea | `c989a9c8-3181-4706-9b73-fb9074756232` | held | PASS | [{'label': 'Final', 'scores': '3.5/3/3/3.5/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/3.5/3.5/3.5/4 = 3.70'}] |
| [79000760](79000760/README.md) | Wilcox, Albert Spencer, Building | Lihue | `963d48de-f890-4d88-8ed1-bcfe7ad1d04a` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3/3/3.5/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/3.5/3.5/3.5/4 = 3.70'}] |
| [83000254](83000254/README.md) | Kilauea School | Kilauea | `fb4d7dd8-b824-46bc-8746-9bf1eb32a3c2` | held | HELD | [{'label': 'Final', 'scores': '3.0/2.5/3.0/3.5/2.0 = 2.80'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.0 = 3.20'}] |
| [89002011](89002011/README.md) | US Post Office--Lihue | Lihue | `108e6e84-6272-45fa-9e5a-156dc790e01f` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.0/3.0/3.0/1.5 = 2.70'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/1.5 = 3.20'}] |
| [90000344](90000344/README.md) | Hanalei Elementary School | Hanalei | `4bfe6296-e13c-45d8-a15c-afd88c2346cd` | finished | PASS | [{'label': 'Final', 'scores': '3.5/2.5/2.5/3.5/4.0 = 3.20'}, {'label': 'Re-Judge', 'scores': '4.0/4.0/3.5/3.5/4.0 = 3.80'}] |
| [93000725](93000725/README.md) | Wilcox, Albert Spencer, Beach House | Hanalei | `13b50fad-8a7e-42e2-ac08-d5f7d24654f5` | held | HELD | [{'label': 'Final', 'scores': '3.0/2.5/3.0/2.5/2.0 = 2.60'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [93000773](93000773/README.md) | Camp Sloggett | Kokee | `944e15ee-1f15-4ed3-aa8e-71ebb161034f` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3/4/4 = 3.60'}] |
| [93000774](93000774/README.md) | Kilauea Plantation Head Bookkeeper's House | Kilauea | `c86c60a1-6555-4c58-aa37-009629b99fcb` | held | PASS | [{'label': 'Final', 'scores': '4/3.5/4/4/4 = 3.90'}] |
| [93000775](93000775/README.md) | Kilauea Plantation Head Luna's House | Kilauea | `4d6c47ed-a17a-479a-b2d0-bbf18749cc24` | held | PASS | [{'label': 'Final', 'scores': '3.5/3.5/4/4/3 = 3.60'}] |
| [93000776](93000776/README.md) | Kong Lung Store | Kilauea | `20dacb26-d827-4290-9c80-2df18df6c989` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3/3.5/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4/3 = 3.50'}] |
| [93000777](93000777/README.md) | Kilauea Plantation Manager's House | Kilauea | `5cd69ebf-29bf-4278-a3d2-587ee72204e8` | finished | PASS | [{'label': 'Final', 'scores': '4.0/3.5/4.0/3.5/3.0 = 3.60'}] |
| [93001033](93001033/README.md) | Hanapepe Town Lot No. 18 | Hanapepe | `94fba371-884f-46bc-9849-30ed395fdde2` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.0/3.5/3.0/2.5 = 3.00'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/4.0/3.0/3.5 = 3.50'}] |
| [96000398](96000398/README.md) | Yamase Building | Waimea | `1dd4c419-8cdb-4479-9b16-37c70120bbf3` | held | PASS | [{'label': 'Final', 'scores': '3.5/3.0/4.0/3.0/2.5 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/4.0/3.0/3.5 = 3.50'}] |
| [96001504](96001504/README.md) | Civilian Conservation Corps Camp in Kok'e State Park | Koke'e | `b525cb86-14b0-4b2c-bc6a-6d5cab40b9ab` | held | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/4.0/3.5 = 3.60'}] |

## Census refs without a sculpt script yet

- 03001048 Kaua'i Belt Road--North Shore section — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 05000536 Pu'u'opae Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 100006139 Coco Palms Resort — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100010092 Sakuichi and Chieko Matsumoto Residence — status queued, held: matched nearest footprint 9.0m/123.6m2 (score 31, assumptive) but NPS nomination Text/Photos not digitized (placeholder returned 2026-12-29); no evidence to sculpt individually yet
- 66000296 Old Sugar Mill of Koloa — status unmatched, held: site: tier S, never forced into a building footprint
- 66000297 Wailua Complex of Heiaus — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000298 Cook Landing Site — status unmatched, held: site: tier S, never forced into a building footprint
- 66000299 Russian Fort — status unmatched, held: structure: tier S, never forced into a building footprint
- 73000676 Waioli Mission District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 73000677 Menehune Fishpond — status unmatched, held: site: tier S, never forced into a building footprint
- 74000722 Grove Farm — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78001025 Lihue Hongwanji Mission — status unmatched, held: no defensible footprint: nearest candidate edge 216m+, centroid 160m+; temple complex not in Overture near NRHP point
- 78003436 Grove Farm (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79000757 Hanalei Pier — status unmatched, held: structure: tier S, never forced into a building footprint
- 79000758 Seto Building — status unmatched, held: no candidate footprint within 300m of NRHP point
- 79000759 Kilauea Point Light Station — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79000761 Grove Farm Company Locomotives — status unmatched, held: structure: tier S, never forced into a building footprint
- 81000204 Lihue Civic Center Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83000252 Haraguchi Rice Mill — status unmatched, held: structure: tier S, never forced into a building footprint
- 83000253 Opaekaa Road Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 84000203 Gay, Charles, House — status unmatched, held: no candidate footprint within 300m of NRHP point (nearest centroid ~392m)
- 84000270 Kikiaola — status unmatched, held: structure: tier S, never forced into a building footprint
