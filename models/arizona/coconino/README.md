# Coconino County, Arizona — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `arizona-coconino-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 136 · sculpt scripts: 43 · packages built: 43 · package failures: 0 · census refs without sculpt: 93
- Index counts: `{"entries": 136, "finished": 10, "held": 33, "queued": 0, "unmatched": 93, "publishableRefs": 10}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [07001099](07001099/README.md) | Hart Store | Sedona | `39453887-89e7-4d6a-a745-e6bc65a11e79` | held | HELD | [{'label': 'Blind', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [08000810](08000810/README.md) | Sedona Ranger Station | Sedona | `2b35fb8d-b270-4f91-8e23-308e17e47caf` | held | HELD | [{'label': 'Blind', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [09000174](09000174/README.md) | Ice House, The | Flagstaff | `4fdfd452-cc49-406e-8807-86f599fade81` | held | HELD | [{'label': 'Blind', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '3/3/2/3/3 = 2.80'}] |
| [13000784](13000784/README.md) | Albright, Horace M., Training Center | Grand Canyon | `e1790463-1271-4bc6-8ccf-8e659d0c37d5` | held | HELD | [{'label': 'Blind', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [66000172](66000172/README.md) | Lowell Observatory | Flagstaff | `41c72028-823f-4b2f-ae37-ad40ca51049e` | held | HELD | [{'label': 'Blind', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '4/3/3/3/2 = 3.00'}] |
| [74000334](74000334/README.md) | El Tovar Hotel | Grand Canyon | `42188571-0564-41fc-89e9-ee15b2eac60d` | held | HELD | [{'label': 'Blind', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}] |
| [74000335](74000335/README.md) | Hermits Rest Concession Building | Grand Canyon | `b277e011-0c15-43aa-8fff-528bd480d657` | held | HELD | [{'label': 'Blind', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '3/2/3/3/3 = 2.80'}] |
| [74000337](74000337/README.md) | Grand Canyon Railroad Station | Grand Canyon | `7e07b28e-09f2-4884-b14b-f00ec8afeb44` | held | HELD | [{'label': 'Blind', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '4/3/3/4/3 = 3.40'}] |
| [74000450](74000450/README.md) | Superintendent's Residence | Grand Canyon | `3ac0f44f-deda-4c4d-bcc8-49310ae23307` | held | HELD | [{'label': 'Blind', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '3/2/3/3/3 = 2.80'}] |
| [75000219](75000219/README.md) | Ranger's Dormitory | Grand Canyon | `2b7a1141-6527-47e2-b41c-7be041cf14cb` | held | HELD | [{'label': 'Blind', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '4/3/3/4/2 = 3.20'}] |
| [75000227](75000227/README.md) | O'Neill, Buckey, Cabin | Grand Canyon | `77afcd34-9369-497f-aa30-f843324fe235` | held | HELD | [{'label': 'Blind', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '4/2/3/3/2 = 2.80'}] |
| [75000341](75000341/README.md) | Homestead, The | Flagstaff | `e38ed0a7-526f-4686-90a8-b4124f3a90cd` | held | HELD | [{'label': 'Blind', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '3/3/4/4/2 = 3.20'}] |
| [77000232](77000232/README.md) | Bank Hotel | Flagstaff | `66a48f7f-c790-4945-a2b5-e1fa709487b1` | held | HELD | [{'label': 'Blind', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}] |
| [78000543](78000543/README.md) | Weatherford Hotel | Flagstaff | `b837448d-af47-4685-b95b-1217dadd5199` | held | HELD | [{'label': 'Blind', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '3/3/3/4/4 = 3.40'}] |
| [79000416](79000416/README.md) | Riordan Estate | Flagstaff | `7d43d1cb-f6c6-4cbe-b88e-c77b390119d7` | held | HELD | [{'label': 'Blind', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}] |
| [82001722](82001722/README.md) | Grand Canyon North Rim Headquarters | Grand Canyon | `710e36a6-0521-4ab0-a3b0-b297ad952625` | held | HELD | [{'label': 'Blind', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [84000389](84000389/README.md) | Milligan House | Flagstaff | `6e3115ab-1f12-4f92-88cc-a93347983d84` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/4/4 = 3.80'}] |
| [84000446](84000446/README.md) | Clark, J. M., House | Flagstaff | `a4c85ba8-c06d-43fb-999f-1aa861ac9b58` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/4/3 = 3.40'}] |
| [84000529](84000529/README.md) | Ashurst House | Flagstaff | `4a44dcae-87f5-47a9-aea3-74af490e2546` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/4 = 4.00'}] |
| [85000147](85000147/README.md) | La Iglesia Metodista Mexicana, El Divino Redentor | Flagstaff | `f355262b-6cdc-47d1-a91c-913c816f99a3` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/3/3 = 3.60'}] |
| [86000898](86000898/README.md) | Prochnow House | Flagstaff | `6be73c95-cd30-451b-afc0-f675b4106e70` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/4/2 = 3.40'}] |
| [86000903](86000903/README.md) | Flagstaff Armory | Flagstaff | `530aa42c-7bb8-40cd-8c6b-0b4e0e89ed50` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/2/2 = 2.40'}] |
| [86000905](86000905/README.md) | Coconino County Hospital Complex | Flagstaff | `5088b147-7c96-4ea4-8445-22df7059fa9f` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}] |
| [86000906](86000906/README.md) | La Cuidad de Mexico Grocery | Flagstaff | `482281e2-c4c3-4b64-9635-e4041c7c2b65` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/4/2 = 3.20'}] |
| [86000907](86000907/README.md) | Our Lady of Guadaloupe Church | Flagstaff | `0d5ba1f4-9b02-4692-837e-bf28bf1ef2cc` | finished | PASS | 4.0 |
| [86000908](86000908/README.md) | C & M Garage | Flagstaff | `dbe02343-2d3e-4ed2-88b1-4a06a2441527` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/3 = 3.20'}] |
| [86000909](86000909/README.md) | House at 720 Grand Canyon Avenue | Flagstaff | `fa06a709-67c7-495b-8aec-8b39fd9394ea` | finished | PASS | 3.6 |
| [86000910](86000910/README.md) | Campbell, H. E., House | Flagstaff | `8953f6a0-c764-4602-ac32-217833f70add` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}] |
| [86000911](86000911/README.md) | Presbyterian Church Parsonage | Flagstaff | `869bba8a-08fa-4c4d-88e2-ef2dbe058939` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/4/3 = 3.40'}] |
| [86000912](86000912/README.md) | Brannen-Devine House | Flagstaff | `72a2f46e-e969-4b93-9897-e722a162ae71` | held | HELD | [{'label': 'Re-Judge', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Identity caps applied honestly per README identity_held flags.'}, {'label': 'Final', 'scores': '3.5/3.5/3/4/3 = 3.40'}] |
| [86000913](86000913/README.md) | House at 310 South Beaver | Flagstaff | `1824c693-0cf2-404a-9ab3-871f2db9d1fe` | held | HELD | [{'label': 'Re-Judge', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Identity caps applied honestly per README identity_held flags.'}, {'label': 'Final', 'scores': '3.5/3/3.5/4/2.5 = 3.30'}] |
| [87001342](87001342/README.md) | South Beaver School | Flagstaff | `36d40a63-ec95-43b2-a802-2e5aa2a3a33a` | finished | PASS | 3.7 |
| [87001411](87001411/README.md) | Grand Canyon Power House | Grand Canyon National Park | `c3159937-5a1b-493a-814b-b90cafb2ed94` | finished | PASS | [{'label': 'Re-Judge', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Identity caps applied honestly per README identity_held flags.'}, {'label': 'Final', 'scores': '4/3.5/4/3.5/3.5 = 3.70'}] |
| [87001412](87001412/README.md) | Grand Canyon Park Operations Building | Grand Canyon National Park | `257e62b5-b9f9-4a02-9f78-6363306d1245` | held | HELD | [{'label': 'Re-Judge', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Identity caps applied honestly per README identity_held flags.'}, {'label': 'Final', 'scores': '3.5/3.5/4/3.5/2.5 = 3.40'}] |
| [87002480](87002480/README.md) | Kendrick Lookout Cabin | Pumpkin Center | `0174a6be-4b42-49bc-8498-8adde811b98c` | held | HELD | [{'label': 'Re-Judge', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Identity caps applied honestly per README identity_held flags.'}, {'label': 'Final', 'scores': '3.5/4/4/3.5/2.5 = 3.50'}] |
| [87002481](87002481/README.md) | Volunteer Lookout Cabin | Bellemont | `a9dfa453-1190-4e6f-ac5f-6d787a3655a6` | held | PASS | 3.5 |
| [91001576](91001576/README.md) | First Baptist Church | Flagstaff | `124d3e87-7407-4ab0-8f75-4981d3991e70` | finished | PASS | 3.6 |
| [93000519](93000519/README.md) | Big Springs Ranger Station | Big Springs | `543df1c6-4ea0-4328-a2bd-2d76e2896f74` | held | HELD | [{'label': 'Re-Judge', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Identity caps applied honestly per README identity_held flags.'}, {'label': 'Final', 'scores': '4/3.5/4/3.5/2.5 = 3.50'}] |
| [93000521](93000521/README.md) | Moqui Ranger Station | Tusayan | `87cb1a0c-0c99-463b-a074-4babc5ca2abc` | held | HELD | [{'label': 'Re-Judge', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Identity caps applied honestly per README identity_held flags.'}, {'label': 'Final', 'scores': '4/4/4/4/2.5 = 3.70'}] |
| [94000396](94000396/README.md) | Eldredge, Dean, Museum | Flagstaff | `50f73e08-c951-42d8-a08f-218e4a2a7c07` | finished | PASS | 3.5 |
| [96001362](96001362/README.md) | Tuba Trading Post | Tuba City | `4edcc709-c50b-4a6f-bf36-ba386ac06a7c` | finished | PASS | [{'label': 'Re-Judge', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Identity caps applied honestly per README identity_held flags.'}, {'label': 'Final', 'scores': '3.5/3.5/4/4/3.5 = 3.70'}] |
| [98000356](98000356/README.md) | DelSue Motor Inn | Williams | `7bf550ec-4e1c-424b-8927-3e334c4c42e9` | held | PASS | 3.5 |
| [98001040](98001040/README.md) | Krenz-Kerley Trading Post | Tuba City | `97d51025-2da9-4808-a1fe-3594f2c85434` | held | HELD | [{'label': 'Re-Judge', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Identity caps applied honestly per README identity_held flags.'}, {'label': 'Final', 'scores': '4/4.5/4/4/2.5 = 3.80'}] |

## Census refs without a sculpt script yet

- 00000319 Grand Canyon Railway — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 01000002 USFS Fort Valley Experimental Forest Station Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 03001489 Jordan Ranch — status unmatched, held: no defensible footprint: best candidate score 21.7, identity/size convergence failed (see tranche reports)
- 04000257 Fort Tuthill Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 07000278 Grand Canyon Airport Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 07001348 Kane Ranch Headquarters — status unmatched, held: site: tier S, never forced into a building footprint
- 10000107 Flagstaff Southside Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100004595 Sunset Crater-Cinder Lake Apollo Mission Testing and Training Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 10000947 Chapel of the Holy Cross — status unmatched, held: no defensible footprint: best candidate score 29.4, identity/size convergence failed (see tranche reports)
- 14000823 Negrette House — status unmatched, held: no defensible footprint: best candidate score 14.7, identity/size convergence failed (see tranche reports)
- 66000173 Merriam, C. Hart, Base Camp Site — status unmatched, held: site: tier S, never forced into a building footprint
- 66000174 Walnut Canyon National Monument — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000175 Wupatki National Monument — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000176 Navajo National Monument — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74000285 Tusayan Ruins — status unmatched, held: site: tier S, never forced into a building footprint
- 74000336 El Tovar Stables — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74000347 Grandview Mine — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74000348 Water Reclamation Plant — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 75000220 Old Headquarters — status unmatched, held: no defensible footprint: best candidate score 0.0, identity/size convergence failed (see tranche reports)
- 75000343 Grand Canyon Village Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 76000373 Ash Fork Steel Dam — status unmatched, held: structure: tier S, never forced into a building footprint
- 76000374 Lees Ferry — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78000277 Lonely Dell Ranch Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78000542 Fern Mountain Ranch — status unmatched, held: no defensible footprint: best candidate score 0.0, identity/size convergence failed (see tranche reports)
- 79000417 Walnut Canyon Dam — status unmatched, held: structure: tier S, never forced into a building footprint
- 81000134 Navajo Steel Arch Highway Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 82001721 Grand Canyon Lodge — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82001872 Grand Canyon Inn and Campground — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83002989 Railroad Addition Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84000403 First Methodist Episcopal Church and Parsonage — status unmatched, held: no defensible footprint: best candidate score 0.0, identity/size convergence failed (see tranche reports)
- 84000436 Williams Historic Business District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84000641 Coyote Range — status unmatched, held: no defensible footprint: best candidate score 0, identity/size convergence failed (see tranche reports)
- 84000645 Laws Spring — status unmatched, held: site: tier S, never forced into a building footprint
- 85001580 Taylor Cabin Line Camp — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85003370 Hull Cabin Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85003531 Railroad Addition Historic District (Boundary Decrease) — status unmatched, held: no defensible footprint: best candidate score 34.2, identity/size convergence failed (see tranche reports)
- 86000897 Flagstaff Townsite Historic Residential District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86000899 North End Historic Residential District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86000900 Arizona Lumber and Timber Company Office — status unmatched, held: no defensible footprint: best candidate score 38.8, identity/size convergence failed (see tranche reports)
- 86000901 Koch, I. B., House — status unmatched, held: no defensible footprint: best candidate score 21.8, identity/size convergence failed (see tranche reports)
- 86000902 Francis, D. M., House — status unmatched, held: no defensible footprint: best candidate score 0.0, identity/size convergence failed (see tranche reports)
- 86000904 Wilson, Charles, Jr., House — status unmatched, held: no defensible footprint: best candidate score 0.0, identity/size convergence failed (see tranche reports)
- 86001102 Trans-Canyon Telephone Line, Grand Canyon National Park — status unmatched, held: structure: tier S, never forced into a building footprint
- 86001107 Northern Arizona Normal School Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86001206 Cameron Suspension Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 86001360 Railroad Addition Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87001151 Jacob Lake Ranger Station — status unmatched, held: no defensible footprint: best candidate score 0.0, identity/size convergence failed (see tranche reports)
- 87001159 Brow Monument — status unmatched, held: object: tier S, never forced into a building footprint
- 87001436 Mary Jane Colter Buildings (Hopi House, The Lookout, Hermit's Rest, and the Desert View Watchtower) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87002455 Promontory Butte Lookout Complex — status unmatched, held: structure: tier S, never forced into a building footprint
- 87002457 Moqui Lookout Cabin — status unmatched, held: no defensible footprint: best candidate score 0.0, identity/size convergence failed (see tranche reports)
- 87002458 Woody Mountain Lookout Tower — status unmatched, held: structure: tier S, never forced into a building footprint
- 87002459 Mormon Lake Lookout Cabin — status unmatched, held: no defensible footprint: best candidate score 0, identity/size convergence failed (see tranche reports)
- 87002460 Buck Mountain Lookout Tower — status unmatched, held: structure: tier S, never forced into a building footprint
- 87002461 Lee Butte Lookout Tower and Cabin — status unmatched, held: structure: tier S, never forced into a building footprint
- 87002477 Jacob Lake Lookout Tower — status unmatched, held: structure: tier S, never forced into a building footprint
- 87002478 Big Springs Lookout Tower — status unmatched, held: structure: tier S, never forced into a building footprint
- 87002479 Dry Park Lookout Cabin and Storage Sheds — status unmatched, held: no defensible footprint: best candidate score 0, identity/size convergence failed (see tranche reports)
- 87002482 Grandview Lookout Tower and Cabin — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001603 Dead Indian Canyon Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001605 Pumphouse Wash Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001614 Midgley, W. W., Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001660 Walnut Canyon Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001664 Canyon Diablo Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001666 Canyon Padre Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 89000374 Rural Route 66, Parks — status unmatched, held: structure: tier S, never forced into a building footprint
- 89000375 Rural Route 66, Brannigan Park — status unmatched, held: structure: tier S, never forced into a building footprint
- 89000376 Urban Route 66, Williams — status unmatched, held: structure: tier S, never forced into a building footprint
- 89000377 Abandoned Route 66, Parks (1921) — status unmatched, held: structure: tier S, never forced into a building footprint
- 89000378 Abandoned Route 66, Parks (1931) — status unmatched, held: structure: tier S, never forced into a building footprint
- 89000379 Rural Route 66, Pine Springs — status unmatched, held: structure: tier S, never forced into a building footprint
- 89000380 Abandoned Route 66, Ash Fork Hill — status unmatched, held: structure: tier S, never forced into a building footprint
- 91001857 Pendley Homestead Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 91001945 Grandview Lookout Tree — status unmatched, held: site: tier S, never forced into a building footprint
- 91001946 Tater Point Lookout Tree — status unmatched, held: site: tier S, never forced into a building footprint
- 91001947 Hull Tank Lookout Tree — status unmatched, held: site: tier S, never forced into a building footprint
- 91001948 Summit Mountain Lookout Tree — status unmatched, held: site: tier S, never forced into a building footprint
- 91001950 Little Mountain Lookout Tree — status unmatched, held: site: tier S, never forced into a building footprint
- 91001951 Tusayan Lookout Tree — status unmatched, held: site: tier S, never forced into a building footprint
- 91001952 Telephone Hill Lookout Tree — status unmatched, held: site: tier S, never forced into a building footprint
- 91001953 Tipover Lookout Tree — status unmatched, held: site: tier S, never forced into a building footprint
- 91001954 Corral Lake Lookout Tree — status unmatched, held: site: tier S, never forced into a building footprint
- 91001955 Fracas Lookout Tree — status unmatched, held: site: tier S, never forced into a building footprint
- 91001962 Cooper Ridge Lookout Tree — status unmatched, held: site: tier S, never forced into a building footprint
- 93000305 Museum of Northern Arizona Exhibition Building — status unmatched, held: no defensible footprint: best candidate score 19.0, identity/size convergence failed (see tranche reports)
- 93000520 Camp Clover Ranger Station — status unmatched, held: no defensible footprint: best candidate score 0.0, identity/size convergence failed (see tranche reports)
- 94001503 Desert View Watchtower Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 95000155 Barney Flat Historic Railroad Logging Landscape — status unmatched, held: site: tier S, never forced into a building footprint
- 95001226 Grand Canyon Village Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97001086 Railroad Addition Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97001234 Lee's Ferry and Lonely Dell Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97001603 Williams Residential Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 99001066 Two Spot Logging Train — status unmatched, held: structure: tier S, never forced into a building footprint
