# Yavapai County, Arizona — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `arizona-yavapai-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 127 · sculpt scripts: 67 · packages built: 67 · package failures: 0 · census refs without sculpt: 60
- Index counts: `{"entries": 127, "finished": 14, "held": 53, "queued": 0, "unmatched": 60, "publishableRefs": 14}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000103](00000103/README.md) | Ash Fork Maintenance Camp | Ash Fork | `f22451d6-bd7f-40ba-a768-f5a1e39fc423` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/4/2.5 = 3.40'}] |
| [00000812](00000812/README.md) | Toltec Lodge | Prescott | `45c0bcf7-0cf2-4485-b71e-ae9865e56775` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [04000512](04000512/README.md) | Mountain States Telephone and Telegraph Exchange Building | Prescott | `38b88168-4b82-4c6d-9869-08f46ab00183` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3.5/2 = 2.90'}] |
| [04000719](04000719/README.md) | Mayer Red Brick Schoolhouse | Mayer | `3ecd1fe2-04b5-4986-92ad-7feb867b9da2` | finished | PASS | 3.9 |
| [07000991](07000991/README.md) | Peeples Valley School | Peeples Valley | `d1e84457-d3d6-40ad-aa61-9bdf10f3b021` | held | PASS | 3.7 |
| [100003126](100003126/README.md) | Camp Verde Grammar School | Camp Verde | `c408e6a6-3f93-4961-9d46-74fdf6141960` | held | HELD | [{'label': 'Final', 'scores': '3/2.5/2.5/3.5/3 = 2.90'}] |
| [10000518](10000518/README.md) | Tuzigoot Museum | Clarkdale | `1cd520d5-756b-4555-a9c8-7b2538d740de` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}] |
| [100008708](100008708/README.md) | Schuerman Homestead House | Sedona | `a7f78cba-bc16-4935-a49d-0730775916d8` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.5/2/2.5/4 = 2.70'}] |
| [16000631](16000631/README.md) | Beaver Creek School | Rimrock | `70b2c9bd-d82e-4e71-871d-d8354df9a571` | finished | PASS | 3.9 |
| [71000121](71000121/README.md) | Old Governor's Mansion | Prescott | `d33c6123-31da-4e3b-bcd5-ab3f1b78d162` | finished | PASS | 3.7 |
| [75000362](75000362/README.md) | Clear Creek Church | Camp Verde | `369ba232-e965-47e0-b878-4753acba68dd` | held | PASS | 3.6 |
| [75000365](75000365/README.md) | Prescott Public Library | Prescott | `48030527-bab3-46da-a1e4-e6f7a2aa30d9` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2.5/2 = 2.70'}] |
| [76000382](76000382/README.md) | Palace Station District | Prescott | `e3f854b4-5842-4daa-a73d-fb0bf5f4ae2c` | held | HELD | [{'label': 'Final', 'scores': '3/3/3.5/4/3.5 = 3.40'}] |
| [77000241](77000241/README.md) | Yavapai County Courthouse | Prescott | `1dd32777-bfad-4a27-b822-de61ece8e2ae` | held | HELD | [{'label': 'Final', 'scores': '3/3.5/3/3.5/4 = 3.40'}] |
| [78003217](78003217/README.md) | Blumberg House | Prescott | `d8c6e51a-f253-4af7-9a10-5cbb1e0787b0` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [78003218](78003218/README.md) | Brinkmeyer House | Prescott | `a1df4f72-3576-46bd-9441-fbf5d7f8d142` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3/3.5/2 = 3.10'}] |
| [78003219](78003219/README.md) | Burmister/Timerhoff House | Prescott | `e15724dd-0330-44c7-b0fe-9b41571038c8` | held | PASS | 3.6 |
| [78003220](78003220/README.md) | Clark House | Prescott | `d7292ae9-3087-4aad-a46b-a1c953429f8a` | held | HELD | [{'label': 'Final', 'scores': '3/3.5/3.5/3.5/2 = 3.10'}] |
| [78003222](78003222/README.md) | Day House | Prescott | `1441e960-31b4-49ea-b3db-bd0506746046` | held | HELD | [{'label': 'Final', 'scores': '3/3.5/3.5/3.5/3.5 = 3.40'}] |
| [78003223](78003223/README.md) | Detwiler House | Prescott | `232e3145-2c9c-40ed-baef-4f3f95b6ce75` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3/3.5/4 = 3.40'}] |
| [78003224](78003224/README.md) | Drake House | Prescott | `a929fbef-9f6a-4a8f-b0ab-1d1e9b090745` | held | HELD | [{'label': 'Blind', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '3.5/3/3.5/3.5/3 = 3.30'}] |
| [78003226](78003226/README.md) | Elks Building and Theater | Prescott | `30215b7f-b240-47aa-9569-e560129a0f92` | held | PASS | [{'label': 'Blind', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '3/3.5/3.5/4/3.5 = 3.50'}] |
| [78003227](78003227/README.md) | First Congregational Church and Parsonage | Prescott | `6efefa53-2b01-45c8-b5e2-50d801626593` | held | HELD | [{'label': 'Blind', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '3.5/3/3/3.5/3 = 3.20'}] |
| [78003228](78003228/README.md) | Fisher/Goldwater House | Prescott | `9fe6854e-ecc7-4932-be1f-2fe4d1989db9` | held | PASS | 3.6 |
| [78003229](78003229/README.md) | Fredericks House | Prescott | `d0bdcbc1-6d4e-4e83-a752-c419a61a639b` | held | HELD | [{'label': 'Blind', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '3/3/3/3.5/2.5 = 3.00'}] |
| [78003230](78003230/README.md) | Gage/Murphy House | Prescott | `566cc23a-e110-4abe-be87-dc5cc22b69fc` | held | HELD | [{'label': 'Blind', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [78003232](78003232/README.md) | Hawkins House | Prescott | `b1c414e1-7e26-4d78-bf96-9800ed3c66e3` | held | PASS | 3.5 |
| [78003233](78003233/README.md) | Hazeltine House | Prescott | `3e049078-72ac-4041-a6b5-1f8076908999` | held | HELD | [{'label': 'Blind', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '3/3/3.5/3.5/2.5 = 3.10'}] |
| [78003234](78003234/README.md) | Head House | Prescott | `09130667-ae54-435f-88c1-0ab30be042e3` | held | HELD | [{'label': 'Blind', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '3/2.5/3/3.5/2.5 = 2.90'}] |
| [78003235](78003235/README.md) | Hill House | Prescott | `0699ef44-cda1-4990-b92d-71b043b9481d` | held | HELD | [{'label': 'Blind', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '3.5/3/3.5/3.5/3 = 3.30'}] |
| [78003237](78003237/README.md) | Lawler-Hetherington Double House | Prescott | `502d195d-c049-4818-87b4-c696d5953e67` | held | HELD | [{'label': 'Blind', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '3.5/3/3/3.5/3 = 3.20'}] |
| [78003240](78003240/README.md) | Martin/Ling House | Prescott | `e97b60e9-ee35-479c-9b99-51ea7c4d8ed1` | held | HELD | [{'label': 'Blind', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '3.5/3/3.5/3.5/3 = 3.30'}] |
| [78003243](78003243/README.md) | Morrison House | Prescott | `93d0f56d-74fe-4450-8f06-476a21793aad` | held | PASS | 3.5 |
| [78003245](78003245/README.md) | Otis House | Prescott | `d7292ae9-3087-4aad-a46b-a1c953429f8a` | held | HELD | [{'label': 'Blind', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '3.5/3/3/3/2 = 2.90'}] |
| [78003250](78003250/README.md) | Robinson, A. W., Building | Prescott | `59f723b1-40e6-4635-8dc2-10f3e843c933` | held | HELD | [{'label': 'Blind', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3 = 3.40'}] |
| [78003251](78003251/README.md) | Sacred Heart Catholic Church and Rectory | Prescott | `421988c9-9d65-4309-86e2-f4ca46c0d428` | held | HELD | [{'label': 'Blind', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '3/3/3.5/3.5/3 = 3.20'}] |
| [78003252](78003252/README.md) | Hill, Sam, Hardware | Prescott | `f916e43f-b2c2-452c-991a-2cc8713bc92f` | held | HELD | [{'label': 'Blind', 'scores': 'massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.'}, {'label': 'Final', 'scores': '3/3/3.5/4/2.5 = 3.20'}] |
| [78003253](78003253/README.md) | Sewall House | Prescott | `f7ffa2eb-09fa-4394-875e-0e110db841e1` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3.5/3.5/2.5 = 3.20'}] |
| [78003255](78003255/README.md) | Sloan House | Prescott | `574065a1-6924-4b1f-ae9a-ef8e5dc6c5e2` | held | HELD | [{'label': 'Final', 'scores': '4/3.5/4/3.5/2.5 = 3.50'}] |
| [78003257](78003257/README.md) | Wells House | Prescott | `c162a7a4-754b-40aa-88ff-f6334a4d94b3` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3.5/3.5/2.5 = 3.20'}] |
| [78003259](78003259/README.md) | Wilder House | Prescott | `1378a49c-eb89-423a-a561-052f89c0853c` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/4/3/3 = 3.40'}] |
| [79000429](79000429/README.md) | Hassayampa Hotel | Prescott | `6afd46f9-ad94-4890-8b7a-f5ece56114b9` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/4/3.5/4.5 = 3.80'}] |
| [82001662](82001662/README.md) | Clark Memorial Clubhouse | Clarkdale | `a1d2c1bf-88d4-49ed-af07-bb932243af43` | finished | PASS | 3.5 |
| [82002091](82002091/README.md) | Goldwater, Henry, House | Prescott | `76e469df-6a20-4a04-8fa1-50cb5232b4a5` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/4/3/3 = 3.40'}] |
| [82004978](82004978/README.md) | Santa Fe, Prescott and Phoenix Railroad Depot | Prescott | `eb6f31ca-7bc7-4b0b-8019-96809d765650` | finished | PASS | 3.7 |
| [83003495](83003495/README.md) | Hotel Vendome | Prescott | `d5552316-3b8b-48d0-8a51-1d25b886251d` | finished | PASS | 3.6 |
| [83003496](83003496/README.md) | Mormon Church | Prescott | `68a9c159-44a7-4f12-924a-598854a0d591` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3.5/3.5/2.5 = 3.20'}] |
| [84000772](84000772/README.md) | Hill, Samuel, Hardware Company Warehouse | Prescott | `b3da945d-67cf-450d-900b-051f5048cffc` | finished | PASS | [{'label': 'Final', 'scores': '4/3.5/4/4/4 = 3.90'}] |
| [86002147](86002147/README.md) | Building at 826 North Main Street | Cottonwood | `80154800-14a8-47f5-ab4a-8a6017938c66` | finished | PASS | 3.6 |
| [86002149](86002149/README.md) | Clemenceau Public School | Cottonwood | `cca5e539-d800-448e-9546-441c206f7a9f` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3 = 3.40'}] |
| [86002150](86002150/README.md) | Edens House | Cottonwood | `69a8a752-7292-452c-9382-140d8ebf4f28` | held | HELD | [{'label': 'Final', 'scores': '4/3.5/4/3.5/2.5 = 3.50'}] |
| [86002152](86002152/README.md) | Master Mechanic's House | Cottonwood | `45d58098-f6d1-4eb2-a6d6-5125b1d1b3ed` | finished | PASS | [{'label': 'Final', 'scores': '4/3.5/4/3.5/3.5 = 3.70'}] |
| [86002154](86002154/README.md) | Smelter Machine Shop | Cottonwood | `3bef767f-a8fc-4ec2-9a21-79648ba8c5f7` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/4/3.5/2.5 = 3.40'}] |
| [86002159](86002159/README.md) | Superintendent's Residence | Cottonwood | `b61790f8-d4f8-49b8-afa9-01bd33a260c2` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3.5/3.5/2.5 = 3.20'}] |
| [86002164](86002164/README.md) | UVX Smelter Operations Complex | Cottonwood | `e4b9ffd5-d9a6-4178-b5e6-89c97152f668` | held | PASS | 3.8 |
| [86002166](86002166/README.md) | Willard House | Cottonwood | `c9928a16-19f0-4440-9181-e6d44b958226` | held | PASS | 3.6 |
| [87002494](87002494/README.md) | Kenwill Apartments | Prescott | `69bde92c-654a-4ce6-b62a-e4ccd8ad348b` | finished | PASS | 3.7 |
| [89000859](89000859/README.md) | Mayer Business Block | Mayer | `188fba88-7e67-4ba9-bdc7-57acd321e5f2` | held | HELD | [{'label': 'Final', 'scores': '3.5/4/4/3.5/2.5 = 3.50'}] |
| [89000860](89000860/README.md) | Mayer Apartments | Mayer | `b701eaa4-1de5-449f-94c9-d549b3ff29d5` | held | PASS | 3.5 |
| [92001568](92001568/README.md) | Groom Creek School | Prescott | `92e05214-14bb-4360-a06e-2bf9e407ad4f` | finished | PASS | 3.8 |
| [93000287](93000287/README.md) | Mulvenon Building | Prescott | `36e729ff-da5b-4022-9aa4-43f73ab2fc75` | held | PASS | 3.9 |
| [93000523](93000523/README.md) | Sycamore Ranger Station | Camp Verde | `dd6f7308-5def-4bc0-8528-f113b5088391` | held | PASS | 3.8 |
| [93000525](93000525/README.md) | Copper Creek Guard Station | Black Canyon City | `0d4fe726-b889-46b0-880c-e755b6a0af85` | held | PASS | 4.2 |
| [93000870](93000870/README.md) | Dunning, Charles H., Log Cabin | Prescott | `798eaaab-7ae0-4ce2-9411-cc21ed0f5589` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [95001363](95001363/README.md) | Arizona Pioneers' Home | Prescott | `b5c23e0b-2e7a-4d0a-9803-5269cfeb817c` | finished | PASS | 3.6 |
| [98000080](98000080/README.md) | Cottage Hotel | Seligman | `535e10f0-71d3-4a5d-9626-2bb690d005d7` | finished | PASS | 4.0 |
| [98001215](98001215/README.md) | Kirkland Store | Kirkland | `81aaf664-fa35-4a91-87ce-cb7e4a980f93` | held | HELD | [{'label': 'Final', 'scores': '3.5/4/4/3.5/2.5 = 3.50'}] |

## Census refs without a sculpt script yet

- 00000463 Pecan Lane Rural Historic Landscape — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 00000497 Cottonwood Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 00001387 Joslin and Whipple Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 00001388 Whipple Heights Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 03000469 Hassayampa Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 04000511 Seligman Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 08000461 Cross Creek Ranch House — status unmatched, held: no defensible footprint: best candidate score 3.1, identity/size convergence failed
- 08001188 North Prescott Townsite Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100002358 OK Ranch Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100011217 Tuzigoot Developed Area Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 12001227 Montezuma Castle National Monument--Back Ranch Historic District--Montezuma Well Unit — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000082 Montezuma Castle National Monument — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000196 Jerome Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 71000120 Fort Verde District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 76000383 Walker Charcoal Kiln — status unmatched, held: structure: tier S, never forced into a building footprint
- 77000240 Woolsey Ranchhouse Ruins — status unmatched, held: site: tier S, never forced into a building footprint
- 77001556 Fort Verde District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78000569 Verde River Sheep Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 78000570 Poland Tunnel — status unmatched, held: structure: tier S, never forced into a building footprint
- 78000571 Lynx Creek District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78000572 Kay-El-Bar Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78003239 Marks House — status unmatched, held: no defensible footprint: best candidate score 15.2, identity/size convergence failed
- 78003242 Morin House — status unmatched, held: no defensible footprint: best candidate score 23.9, identity/size convergence failed
- 78003247 Peter House — status unmatched, held: no defensible footprint: best candidate score 20.0, identity/size convergence failed
- 78003249 Roberts House — status unmatched, held: no defensible footprint: best candidate score 29.2, identity/size convergence failed
- 78003254 Shekels House — status unmatched, held: no defensible footprint: best candidate score 28.7, identity/size convergence failed
- 78003583 Courthouse Plaza Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 81000139 Iron Turbine Windmill — status unmatched, held: structure: tier S, never forced into a building footprint
- 85000056 Gardner, James I., Store — status unmatched, held: no defensible footprint: best candidate score 12.0, identity/size convergence failed
- 85003108 US Post Office and Courthouse--Prescott Main — status unmatched, held: no defensible footprint: best candidate score 9.4, identity/size convergence failed
- 86000146 Wingfield, Robert W., House — status unmatched, held: no defensible footprint: best candidate score 30.0, identity/size convergence failed
- 86002157 Strahan House — status unmatched, held: no defensible footprint: best candidate score 0.0, identity/size convergence failed
- 86002162 Thompson Ranch — status unmatched, held: no defensible footprint: best candidate score 0.0, identity/size convergence failed
- 87002490 Mingus Lookout Complex — status unmatched, held: structure: tier S, never forced into a building footprint
- 87002491 Hyde Mountain Lookout House — status unmatched, held: no defensible footprint: best candidate score 0, identity/size convergence failed
- 88001637 Walnut Grove Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001639 Verde River Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001641 Lynx Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001651 Broadway Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001671 Perkinsville Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001673 Walnut Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001682 Hell Canyon Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001684 Little Hell Canyon Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 89000165 East Prescott Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 89001074 Pine Crest Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 89001075 West Prescott Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 91001023 Childs--Irving Hydroelectric Facilities — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 93000512 Beaver Creek Ranger Station — status unmatched, held: no defensible footprint: best candidate score 39.8, identity/size convergence failed
- 93000522 Crown King Ranger Station — status unmatched, held: no defensible footprint: best candidate score 20.6, identity/size convergence failed
- 93000524 Walnut Creek Ranger Station — status unmatched, held: no defensible footprint: best candidate score 0.0, identity/size convergence failed
- 94000829 Prescott Armory Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94001488 Fleury's Addition Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94001489 Rock House — status unmatched, held: no defensible footprint: best candidate score 0.0, identity/size convergence failed
- 95001361 Camp Date Creek — status unmatched, held: site: tier S, never forced into a building footprint
- 97000859 South Prescott Townsite — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97001087 West Prescott Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97001586 Clarkdale Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 99000857 Wingfield, Hank and Myrtle, Homestead — status unmatched, held: no defensible footprint: best candidate score 18.5, identity/size convergence failed
- 99001069 Mile High Park Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 99001274 Fort Whipple--Department of Veterans Affairs Medical Center Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
