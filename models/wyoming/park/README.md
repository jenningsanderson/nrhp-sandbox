# Park County, Wyoming — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `wyoming-park-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 38 · sculpt scripts: 16 · packages built: 16 · package failures: 0 · census refs without sculpt: 22
- Index counts: `{"entries": 38, "finished": 5, "held": 11, "queued": 0, "unmatched": 22, "publishableRefs": 5}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100009598](100009598/README.md) | American Legion Hall | Powell | `7a324ced-6299-41c8-a184-3bcfc9118fed` | held | HELD | 2.9 |
| [100009599](100009599/README.md) | Sage Creek Community Club | Cody | `52e7acca-19b2-4a75-83cd-de19df3b74b4` | held | HELD | 3.3 |
| [66000759](66000759/README.md) | Wapiti Ranger Station | Wapiti | `fb00c892-519a-42ba-abb2-ca8b9508a826` | held | HELD | 3.0 |
| [73001936](73001936/README.md) | Irma Hotel | Cody | `c3c633ce-fea2-43be-a0da-e5135e22007f` | held | HELD | 3.5 |
| [73001938](73001938/README.md) | Pahaska Tepee | Cody | `ad28592e-47ed-4a23-9877-8f6dd71f9b98` | held | HELD | 3.2 |
| [73001939](73001939/README.md) | T E Ranch Headquarters | Cody | `36542957-9aeb-479e-a8d5-8bc41f5fc194` | held | HELD | [{'label': 'Judge table', 'scores': '3.5 / 3.5 / 3.5 / 3.0 / 3.0 / 3.30 (footprint/massing/roof/facade/identity/mean)'}] |
| [75001906](75001906/README.md) | Buffalo Bill Boyhood Home | Cody | `3788933c-9db5-4bff-8f87-6ae787db8426` | held | HELD | [{'label': 'Judge table', 'scores': '4.0 / 3.5 / 3.5 / 3.5 / 2.0 / 3.30 (footprint/massing/roof/facade/identity/mean)'}] |
| [76001960](76001960/README.md) | Stock Center | Cody | `a2a54d5f-62e5-4211-a3c7-f473a4192977` | held | HELD | [{'label': 'Judge table', 'scores': '3.0 / 3.0 / 2.5 / 3.0 / 2.5 / 2.80 (footprint/massing/roof/facade/identity/mean)'}] |
| [83003362](83003362/README.md) | Norris Museum/Norris Comfort Station | Yellowstone National Park | `473b17cc-ab38-4231-869c-d6055b9737a9` | held | HELD | 3.3 |
| [87000787](87000787/README.md) | US Post Office--Powell Main | Powell | `b388464c-8792-4a7e-bd0a-427e7f73f997` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.5 / 3.5 / 3.0 / 4.0 / 3.60 (footprint/massing/roof/facade/identity/mean)'}] |
| [87000789](87000789/README.md) | US Post Office--Yellowstone Main | Yellowstone | `9d7bd2ee-bd9b-4371-a1ce-69c1fc007e05` | finished | PASS | [{'label': 'Judge table', 'scores': '3.0 / 3.5 / 3.0 / 3.0 / 2.5 / 3.00 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.5 / 4.0 / 3.5 / 3.5 / 4.0 / 3.70 (footprint/massing/roof/facade/identity/mean)'}] |
| [90001388](90001388/README.md) | First National Bank of Meeteetse | Meeteetse | `018aae10-c7a7-4a23-b2d9-fa4c59dd3cc3` | finished | PASS | [{'label': 'Judge table', 'scores': '3.5 / 3.5 / 3.0 / 3.0 / 4.0 / 3.40 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.5 / 4.0 / 3.5 / 3.5 / 4.0 / 3.70 (footprint/massing/roof/facade/identity/mean)'}] |
| [91000998](91000998/README.md) | Blair, Quintin, House | Cody | `0aa0c576-506a-43cf-8303-0d53fd8afe09` | held | HELD | [{'label': 'Judge table', 'scores': '2.5 / 3.0 / 2.5 / 3.0 / 3.0 / 2.80 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.5 / 3.5 / 3.0 / 3.0 / 3.0 / 3.20 (footprint/massing/roof/facade/identity/mean)'}] |
| [93001011](93001011/README.md) | Pioneer School | Clark | `9e067a22-83e1-4441-b194-be3758316d73` | finished | PASS | [{'label': 'Judge table', 'scores': '3.5 / 3.5 / 3.5 / 3.5 / 3.0 / 3.40 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.0 / 3.5 / 3.5 / 3.5 / 3.0 / 3.50 (footprint/massing/roof/facade/identity/mean)'}] |
| [98000907](98000907/README.md) | Ralston Community Clubhouse | Ralston | `4b1b49c9-dfb8-4998-ae67-b93f16bbaa56` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 4.0 / 3.5 / 3.5 / 3.0 / 3.60 (footprint/massing/roof/facade/identity/mean)'}] |
| [99001727](99001727/README.md) | Paul Stock House | Cody | `807b26e2-8dde-42df-aaf8-9ec2815a673c` | held | HELD | [{'label': 'Judge table', 'scores': '2.5 / 3.5 / 3.0 / 3.0 / 2.5 / 2.90 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.5 / 3.5 / 3.5 / 3.0 / 2.5 / 3.20 (footprint/massing/roof/facade/identity/mean)'}] |

## Census refs without a sculpt script yet

- 02000257 Mammoth Hot Springs Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 02000530 North Entrance Road Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 03000581 UXU Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 03001032 Fort Yellowstone — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 03001105 Absaroka Mountain Lodge — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 03001106 Red Star Lodge and Sawmill — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 03001107 Elephant Head Lodge — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 03001108 Goff Creek Lodge — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 03001345 Grand Loop Road Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 13001065 Clay Butte Lookout — status unmatched, held: structure: tier S, never forced into a building footprint
- 71000890 Buffalo Bill Dam — status unmatched, held: structure: tier S, never forced into a building footprint
- 73001937 Colter's Hell — status unmatched, held: site: tier S, never forced into a building footprint
- 74002319 Buffalo Bill Statue — status unmatched, held: object: tier S, never forced into a building footprint
- 82001719 Obsidian Cliff Kiosk — status unmatched, held: structure: tier S, never forced into a building footprint
- 82001835 Lamar Buffalo Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83003361 Downtown Cody Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83003363 Roosevelt Lodge Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85000430 Hayden Arch Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 85003167 Heart Mountain Relocation Center — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87001445 Norris, Madison, and Fishing Bridge Museums — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87001548 Anderson Lodge — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 96000973 Obsidian Cliff — status unmatched, held: site: tier S, never forced into a building footprint
