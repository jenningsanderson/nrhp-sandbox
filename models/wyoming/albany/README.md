# Albany County, Wyoming — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `wyoming-albany-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 39 · sculpt scripts: 23 · packages built: 23 · package failures: 0 · census refs without sculpt: 16
- Index counts: `{"entries": 39, "finished": 8, "held": 15, "queued": 0, "unmatched": 16, "publishableRefs": 8}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03001252](03001252/README.md) | Lincoln School | Laramie | `59b14554-fade-47ac-8b38-3ec3ec18610a` | finished | PASS | 3.6 |
| [07000541](07000541/README.md) | Mountain View Hotel | Centennial | `3c625747-2e59-467f-8d63-56e82187713d` | finished | PASS | 3.6 |
| [11000097](11000097/README.md) | Durlacher House | Laramie | `6f690694-164c-41be-a97f-4a6e8e204e4f` | held | HELD | 3.3 |
| [72001295](72001295/README.md) | Ivinson Mansion and Grounds | Laramie | `5484ec31-aa34-4a14-bb17-a435e0d26db1` | finished | PASS | [{'label': 'Judge table', 'scores': '3.5 / 3.0 / 3.5 / 3.5 / 3.5 / 3.40 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.5 / 3.5 / 4.0 / 3.5 / 3.5 / 3.60 (footprint/massing/roof/facade/identity/mean)'}] |
| [76001947](76001947/README.md) | Libby Lodge | Centennial | `e8c43692-6a51-417d-b260-ab05e03a2252` | held | HELD | [{'label': 'Judge table', 'scores': '3.0 / 3.0 / 3.0 / 3.0 / 3.5 / 3.10 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.5 / 3.5 / 3.5 / 3.0 / 3.5 / 3.40 (footprint/massing/roof/facade/identity/mean)'}] |
| [77001381](77001381/README.md) | Boswell, N. K., Ranch | Woods Landing | `011e975f-25c0-4b8b-8999-06b244935ef2` | held | HELD | [{'label': 'Judge table', 'scores': '3.5 / 3.0 / 3.0 / 3.5 / 2.5 / 3.10 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.5 / 3.0 / 3.5 / 3.5 / 2.5 / 3.20 (footprint/massing/roof/facade/identity/mean)'}] |
| [78002814](78002814/README.md) | Union Pacific Athletic Club | Laramie | `5e006d0e-0af9-4163-8549-3297e82c07b8` | held | HELD | 3.3 |
| [78002815](78002815/README.md) | Wyoming Territorial Penitentiary | Laramie | `32070563-83cf-4ad2-a5d0-02eb603f1a79` | held | HELD | 3.4 |
| [80004298](80004298/README.md) | Blair, Charles E., House | Laramie | `f94f9379-120d-4fd7-89d1-9a500c2f636e` | finished | PASS | 3.7 |
| [80004299](80004299/README.md) | John D. Conley House | Laramie | `11a32be8-5002-4b59-b436-3b47dc3121fa` | held | HELD | 3.4 |
| [80004300](80004300/README.md) | Fort Sanders Guardhouse | Laramie | `60460ad9-218b-4d4d-a132-38dfc31d9f5d` | held | HELD | 3.4 |
| [81000610](81000610/README.md) | East Side School | Laramie | `72f53bb4-65e4-47ef-8c30-35fd5bfc267d` | held | HELD | 3.1 |
| [82001828](82001828/README.md) | Centennial Depot | Centennial | `59ec2f61-0ce6-4c98-b3cd-d96c7a8cc0af` | finished | PASS | 3.5 |
| [82001829](82001829/README.md) | Lehman-Tunnell Mansion | Laramie | `2726cc87-f93a-452a-a525-d2019e1dcaad` | held | HELD | 3.1 |
| [83003359](83003359/README.md) | Cooper Mansion | Laramie | `8524e148-51a2-427a-a55c-f02ab0a93416` | held | HELD | 3.3 |
| [83004266](83004266/README.md) | St. Paulus Kirche | Laramie | `ac159899-2530-47b5-9feb-873e6f03ff7b` | finished | PASS | 3.6 |
| [85003210](85003210/README.md) | Woods Landing Dance Hall | Woods Landing | `db202c27-9609-4046-9928-d4784f4bbe73` | held | HELD | 3.3 |
| [86001398](86001398/README.md) | Barn at Oxford Horse Ranch | Laramie | `14c668f8-9c03-43a7-9730-00d0335905ff` | held | HELD | [{'label': 'Judge table', 'scores': '3.5 / 3.5 / 3.0 / 3.0 / 3.0 / 3.20 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.5 / 3.5 / 3.5 / 3.5 / 3.0 / 3.40 (footprint/massing/roof/facade/identity/mean)'}] |
| [86001468](86001468/README.md) | Vee Bar Ranch Lodge | Laramie | `646104a3-4dee-4dba-b0a1-0c891ef589ed` | held | HELD | [{'label': 'Judge table', 'scores': '3.0 / 3.5 / 3.5 / 3.0 / 2.5 / 3.10 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.5 / 3.5 / 3.5 / 3.5 / 2.5 / 3.30 (footprint/massing/roof/facade/identity/mean)'}] |
| [86001536](86001536/README.md) | Old Main | Laramie | `6b1d12fe-9c07-46f9-b3f4-450ee8812973` | finished | PASS | [{'label': 'Judge table', 'scores': '3.5 / 3.5 / 3.0 / 3.0 / 3.5 / 3.30 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.0 / 3.5 / 3.5 / 3.5 / 3.5 / 3.60 (footprint/massing/roof/facade/identity/mean)'}] |
| [88002532](88002532/README.md) | First National Bank of Rock River | Rock River | `e24d89bb-ceba-437d-9aba-0946c177911e` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.5 / 3.0 / 3.0 / 3.0 / 3.30 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.0 / 4.0 / 3.5 / 3.5 / 3.0 / 3.60 (footprint/massing/roof/facade/identity/mean)'}] |
| [89001068](89001068/README.md) | Brooklyn Lodge | Centennial | `e0e0a7bf-22f2-439c-b237-09cddbd2e027` | held | HELD | [{'label': 'Judge table', 'scores': '2.5 / 3.0 / 2.5 / 3.0 / 2.5 / 2.70 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.5 / 3.0 / 3.0 / 3.0 / 3.0 / 3.10 (footprint/massing/roof/facade/identity/mean)'}] |
| [91000996](91000996/README.md) | William Goodale House | Laramie | `32bcaa72-bc7f-4fab-b110-7c88a2da2775` | held | HELD | [{'label': 'Judge table', 'scores': '3.0 / 3.0 / 2.5 / 3.0 / 2.5 / 2.80 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.5 / 3.5 / 3.0 / 3.5 / 2.5 / 3.20 (footprint/massing/roof/facade/identity/mean)'}] |

## Census refs without a sculpt script yet

- 00001226 Flying Horseshoe Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 09001109 University Neighborhood Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100012058 Laramie West Side Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 13000265 Snow Train Rolling Stock — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 16000860 Ames Monument — status unmatched, held: structure: tier S, never forced into a building footprint
- 73001925 Como Bluff — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78002816 Jelm-Frank Smith Ranch Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84003622 St. Matthew's Cathedral Close — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85000411 DOE Bridge over Laramie River — status unmatched, held: structure: tier S, never forced into a building footprint
- 85003211 Bath Ranch — status unmatched, held: held-unmatched: Bath Ranch, no candidates; extract check found no building within 300m of NRHP point, nearest unnamed ~418m/~427m neither assignable to 1875 stone house/barn complex (footprint missing)
- 86001015 Bath Row — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86001027 Dale Creek Crossing (48AB145) — status unmatched, held: site: tier S, never forced into a building footprint
- 88002541 Laramie Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92000122 Richardson's Overland Trail Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94000273 Centennial Work Center — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94000275 Keystone Work Center — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
