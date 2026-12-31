# Washington County, Utah — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `utah-washington-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 82 · sculpt scripts: 46 · packages built: 46 · package failures: 0 · census refs without sculpt: 36
- Index counts: `{"entries": 82, "finished": 24, "held": 22, "queued": 0, "unmatched": 36, "publishableRefs": 24}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000732](00000732/README.md) | Jepson, James, Jr., House | Virgin | `8012c691-49a2-499f-b57e-251a326f36d2` | finished | PASS | 3.8 |
| [100004812](100004812/README.md) | Christensen, Herbert & Lillian, House | Springdale | `f43d8c3f-57cf-4860-bc7a-2218e5d09776` | held | HELD | [{'label': 'Re-Judge', 'scores': '4/3.5/3.5/3/2.5 = 3.30'}] |
| [100004878](100004878/README.md) | Toquerville Hall | Toquerville | `e1468b57-4e72-4b07-bd0d-f1591b789ec3` | finished | PASS | 3.7 |
| [100007777](100007777/README.md) | La Verkin Hydroelectric Power Plant | La Verkin | `e68b3618-85bf-4aa9-b124-002772620c14` | finished | PASS | 3.9 |
| [70000634](70000634/README.md) | Old Washington County Courthouse | St. George | `6fa507f2-c243-438d-8176-1d817a45b04f` | held | HELD | [{'label': 'Re-Judge', 'scores': '4/3.5/4/4/2.5 = 3.60'}] |
| [71000859](71000859/README.md) | Pine Valley Chapel and Tithing Office | Pine Valley | `64fea7bc-23e9-4b32-86a6-93e69ba2665c` | finished | PASS | 4.2 |
| [71000860](71000860/README.md) | Hamblin, Jacob, House | Santa Clara | `e4fe1bcf-fa53-4b5a-b28b-d0cd2f5ec7b5` | finished | PASS | 3.7 |
| [71000861](71000861/README.md) | Wells Fargo and Company Express Building | Silver Reef | `a996af49-c515-48c9-90fb-353c22c99706` | finished | PASS | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/4 = 3.60'}] |
| [71000862](71000862/README.md) | St. George Tabernacle | St. George | `1bb10e8f-30cf-47c7-bc06-5a960eb687e4` | finished | PASS | [{'label': 'Re-Judge', 'scores': '4/3.5/4/3.5/3.5 = 3.70'}] |
| [71000863](71000863/README.md) | Young, Brigham, Winter Home and Office | St. George | `85869d2b-82ac-41a6-8df4-8a2bac8adb1e` | finished | PASS | [{'label': 'Re-Judge', 'scores': '4/3.5/4/3.5/3.5 = 3.70'}] |
| [71000864](71000864/README.md) | Washington Cotton Factory | Washington | `78987fd7-02b7-48fc-9c89-69bfb76155b2` | held | HELD | [{'label': 'Re-Judge', 'scores': '4/3.5/3.5/3.5/2.5 = 3.40'}] |
| [72001263](72001263/README.md) | Deseret Telegraph and Post Office | Rockville | `b003b4e2-bb9a-4837-b727-b195c2575d8a` | finished | PASS | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/4 = 3.60'}] |
| [77001325](77001325/README.md) | St. George Temple | St. George | `bc26b2cb-d37d-4a04-b429-9d88987421b0` | finished | PASS | [{'label': 'Re-Judge', 'scores': '4/4/4/3.5/3.5 = 3.80'}] |
| [78002709](78002709/README.md) | Blake, Wallace, House | St. George | `50ce73f6-fef8-4a34-a916-665a10771da4` | held | HELD | [{'label': 'Re-Judge', 'scores': '3/3/3/3.5/2.5 = 3.00'}] |
| [78002710](78002710/README.md) | Judd, Thomas, House | St. George | `b12e413c-c1ea-48c5-b90d-7c29a4f0700b` | held | HELD | [{'label': 'Re-Judge', 'scores': '4/3.5/4/3.5/2.5 = 3.50'}] |
| [78002711](78002711/README.md) | Covington, Robert D., House | Washington | `11d4022f-a858-46bb-9093-cfd97d4e1d81` | held | HELD | [{'label': 'Re-Judge', 'scores': '4/3.5/4/3.5/2.5 = 3.50'}] |
| [80003988](80003988/README.md) | Main Building of Dixie College | St. George | `8ffa3e27-9176-47f2-a3d8-3d1ef28fc9d7` | finished | PASS | 3.7 |
| [80003989](80003989/README.md) | Woodward School | St. George | `983ae64e-04b2-4ff5-9a85-b6b80f9f13a8` | held | HELD | [{'label': 'Re-Judge', 'scores': '4/4/4/3.5/2.5 = 3.60'}] |
| [80003990](80003990/README.md) | Naegle Winery | Toquerville | `8299fcb6-33aa-4681-b684-394415afc8f7` | finished | PASS | 3.5 |
| [80003991](80003991/README.md) | Washington Relief Society Hall | Washington | `4bb58e5c-6cc5-4341-a7a5-4f5329ee4136` | finished | PASS | 3.7 |
| [80003992](80003992/README.md) | Washington School | Washington | `206ba7bc-29e6-4317-a7bf-87ec03309d50` | finished | PASS | [{'label': 'Re-Judge', 'scores': '4/3.5/3.5/3.5/3.5 = 3.60'}] |
| [82004184](82004184/README.md) | Forsyth, Thomas, House | Toquerville | `05b7df3d-3bcd-4ee3-8dac-a2be13f83d06` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [84002433](84002433/README.md) | Butler, William F., House | St. George | `0627a730-91b4-4aac-a5d2-5a9e081f3725` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [85000291](85000291/README.md) | Leeds Tithing Office | Leeds | `77fc0d3f-e6d7-48ee-a8df-cb945d6c60c4` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3/2.5 = 3.20'}] |
| [86003704](86003704/README.md) | Grotto Camping Ground South Comfort Station | Springdale | `8120c2ca-f19a-4635-959f-64970dd2e2b8` | held | HELD | [{'label': 'Re-Judge', 'scores': '3/3.5/3/3.5/2 = 3.00'}] |
| [86003705](86003705/README.md) | Grotto Camping Ground North Comfort Station | Springdale | `96d67335-c257-491a-9494-cf000e216f8d` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/4/3.5/3.5/2.5 = 3.40'}] |
| [86003708](86003708/README.md) | South Campground Comfort Station | Springdale | `11feae53-63b7-406a-8d5d-c67e9a296a43` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [86003711](86003711/README.md) | East Entrance Checking Station | Springdale | `ca0a54b3-72f2-4e73-b9b4-3cd9fe059ad8` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/4/3.5/3.5/2.5 = 3.40'}] |
| [86003712](86003712/README.md) | East Entrance Residence | Springdale | `58e83e47-2a50-4445-84ea-01f0169d5098` | held | HELD | [{'label': 'Re-Judge', 'scores': '4/3.5/3.5/3.5/2.5 = 3.40'}] |
| [86003719](86003719/README.md) | Zion Nature Center--Zion Inn | Springdale | `c03a502b-de83-4765-8f55-9aec0597ed3f` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/4/3/3/3.5 = 3.40'}] |
| [86003721](86003721/README.md) | Museum--Grotto Residence | Springdale | `cae4d224-8e01-4783-b857-cea80f93efee` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [88000401](88000401/README.md) | Steele, John, House | Toquerville | `a3c95c36-c4bc-483f-b4ca-a198c918d251` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3/3/4/2.5 = 3.20'}] |
| [91000360](91000360/README.md) | St. George Social Hall | St. George | `8a3c020f-6805-4fa3-b955-305ab2208334` | finished | PASS | 3.6 |
| [91001443](91001443/README.md) | Bradshaw House--Hotel | Hurricane | `77344f4b-57cd-48f5-be4d-4ea12ef34549` | finished | PASS | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/4 = 3.60'}] |
| [91001444](91001444/README.md) | Hurricane Library--City Hall | Hurricane | `d86de6bc-6f82-4b3d-9028-eca929f3fa55` | finished | PASS | 3.8 |
| [92001692](92001692/README.md) | Stanworth, Emanuel and Ursella, House | Hurricane | `61869b58-ee80-44c6-ae90-45c741da705a` | finished | PASS | 3.5 |
| [93000062](93000062/README.md) | Leeds CCC Camp Historic District | Leeds | `d8042a29-b32f-44bd-89e0-de6295319fa5` | finished | PASS | 3.5 |
| [93000063](93000063/README.md) | Isom, Samuel and Elizabeth, House | Hurricane | `4773efe9-9c86-4de3-88c6-d0c9e5b99635` | held | HELD | [{'label': 'Re-Judge', 'scores': '4/3.5/4/3.5/2.5 = 3.50'}] |
| [93000410](93000410/README.md) | Enterprise Meetinghouse | Enterprise | `ac003e4e-7b75-4396-a415-f800c6a6700a` | held | HELD | [{'label': 'Re-Judge', 'scores': '3/4/2.5/4/2.5 = 3.20'}] |
| [93001577](93001577/README.md) | Santa Clara Relief Society House | Santa Clara | `d296a0e5-0753-4579-9545-78773004d9b9` | finished | PASS | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/4.5 = 3.70'}] |
| [98001448](98001448/README.md) | Reber, Frederick and Anna Maria, House | Santa Clara | `33edd241-ed2e-4d5c-a8cf-a16ce2028774` | finished | PASS | 3.8 |
| [98001460](98001460/README.md) | Santa Clara Tithing Company | Santa Clara | `ffd84317-fadb-4baa-b5ea-bb4538ce619a` | finished | PASS | 3.9 |
| [98001461](98001461/README.md) | Graff, George and Bertha, House | Santa Clara | `bf3bed7b-95cb-4945-8f4d-af034af566e2` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [98001462](98001462/README.md) | Hafen, Hans George, House | Santa Clara | `7330d325-94c4-4e6d-ad83-b4b772d10779` | finished | PASS | 3.8 |
| [99000214](99000214/README.md) | Reber, Frederick, Jr., and Mary F., House | Santa Clara | `5581ede0-ca9f-4349-8163-4ed78746bc97` | held | HELD | [{'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [99000215](99000215/README.md) | Leavitt, Lemuel and Mary Ann, House | Santa Clara | `29be6a10-0a5a-4079-a8f8-ff86a249dcb0` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 10000732 Grafton Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100007768 Dixie Hillside “D” — status unmatched, held: object: tier S, never forced into a building footprint
- 100009209 Sugarloaf Hillside Sign — status unmatched, held: site: tier S, never forced into a building footprint
- 100012025 Springdale Hilltop Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 100012039 Springdale Town Jail — status unmatched, held: Extant 1935 CCC red-sandstone Springdale Town Jail (listed 2025, L-plan ~18x14 ft / 23 m2, concrete slab roof, stepped parapet, barred iron door) at 60 Winderland Dr, but no Overture footprint: nearest traces at 23.6 m are 100 m2 and 287 m2 houses, 31 m2 trace at 30.3 m is 5.6x12.3 m wrong form. No defensible footprint; nomination read via Springdale town registration form (NPS pdfhost not digitized).
- 75001834 Fort Pearce — status unmatched, held: site: tier S, never forced into a building footprint
- 77001324 Hurricane Canal — status unmatched, held: structure: tier S, never forced into a building footprint
- 78000281 Cable Mountain Draw Works — status unmatched, held: structure: tier S, never forced into a building footprint
- 79003493 Fort Harmony Site — status unmatched, held: site: tier S, never forced into a building footprint
- 82001718 Zion Lodge Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83003199 Pratt, Orson, House — status unmatched, held: Extant 1862 Orson Pratt House (76 W Tabernacle, now Green Gate Village), but no separable Overture footprint: top candidate 7e53dd40 score 39.6 is a narrow 8x26.4 m merged strip inconsistent with documented 6-bay broadside-to-street house; at published coords 37.10861,-113.58361 the house sits inside a 42x102 m merged village trace. Rejecting assumptive match rather than sculpting wrong trace.
- 85000820 St. George Elementary School — status unmatched, held: St. George Elementary School: STATUS Removed (delisted); point-in footprint is a large later building - no defensible historic footprint, demolished/delisted tier A.
- 86003706 Oak Creek Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86003707 Angels Landing Trail--West Rim Trail — status unmatched, held: structure: tier S, never forced into a building footprint
- 86003709 Zion-Mount Carmel Highway — status unmatched, held: structure: tier S, never forced into a building footprint
- 86003710 East Entrance Sign — status unmatched, held: object: tier S, never forced into a building footprint
- 86003713 South Entrance Sign — status unmatched, held: object: tier S, never forced into a building footprint
- 86003717 South Campground Amphitheater — status unmatched, held: structure: tier S, never forced into a building footprint
- 86003722 Canyon Overlook Trail — status unmatched, held: structure: tier S, never forced into a building footprint
- 86003723 East Rim Trail — status unmatched, held: structure: tier S, never forced into a building footprint
- 86003725 Emerald Pools Trail — status unmatched, held: structure: tier S, never forced into a building footprint
- 86003726 Gateway to the Narrows Trail — status unmatched, held: structure: tier S, never forced into a building footprint
- 86003731 Hidden Canyon Trail — status unmatched, held: structure: tier S, never forced into a building footprint
- 86003732 Crawford Irrigation Canal — status unmatched, held: structure: tier S, never forced into a building footprint
- 86003734 Pine Creek Irrigation Canal — status unmatched, held: structure: tier S, never forced into a building footprint
- 86003736 Pine Creek Residential Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86003738 Oak Creek Irrigation Canal — status unmatched, held: structure: tier S, never forced into a building footprint
- 86003753 Zion Lodge--Birch Creek Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86003914 Grotto Trail — status unmatched, held: structure: tier S, never forced into a building footprint
- 89000281 Santa Clara Hydroelectric Power Plants Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 95000413 Hurricane--LaVerkin Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 95000980 Hurricane Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 95000982 Rockville Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 96000048 Floor of the Valley Road — status unmatched, held: structure: tier S, never forced into a building footprint
- 96000053 Cable Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 97001630 Flanigan Ditch — status unmatched, held: structure: tier S, never forced into a building footprint
