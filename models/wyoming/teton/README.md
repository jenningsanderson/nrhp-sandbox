# Teton County, Wyoming — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `wyoming-teton-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 63 · sculpt scripts: 35 · packages built: 35 · package failures: 0 · census refs without sculpt: 29
- Index counts: `{"entries": 63, "finished": 8, "held": 26, "queued": 0, "unmatched": 29, "publishableRefs": 8}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000790](01000790/README.md) | Queen's Laundry Bath House | Yellowstone National Park | `acd00359-8566-4ee6-a8c2-919fec839885` | finished | PASS | 3.6 |
| [01001428](01001428/README.md) | Flat Creek Ranch | Jackson | `f78793d1-4d95-4179-b9f3-dbf98758e9d2` | held | HELD | 2.5 |
| [01001454](01001454/README.md) | Miller, Grace and Robert, Ranch (Boundary Increase) | Jackson | `0a41e532-c8c8-491f-b238-55c1ca34e8c1` | held | HELD | 3.0 |
| [03000939](03000939/README.md) | Jackson Hole American Legion Post No. 43 | Jackson | `aa21f173-df9b-4227-adce-a7152265c6a7` | held | HELD | 2.9 |
| [03001253](03001253/README.md) | Huff Memorial Library | Jackson | `0ae9e0ef-3576-4208-b1d9-87d7f88d90d3` | held | HELD | 3.2 |
| [100008513](100008513/README.md) | Weston, Henry and Estella, House | Jackson | `7299fbcc-9faf-46e1-8231-3421460123af` | held | HELD | 2.9 |
| [100011059](100011059/README.md) | John Clymer Residence | Teton Village | `4a32a75f-fb9c-40c3-ab94-647ad40e0377` | held | HELD | 2.9 |
| [100011061](100011061/README.md) | Ellen G. Walker Shop | Jackson | `e9a97d7c-5e11-419d-b756-dbcccd1570b3` | held | HELD | 3.1 |
| [100011063](100011063/README.md) | Coe Cabin | Jackson | `e9a97d7c-5e11-419d-b756-dbcccd1570b3` | held | HELD | 2.9 |
| [16000520](16000520/README.md) | Alpenhof Lodge | Teton Village | `0d4c8287-b445-4f27-862c-979b508de2f5` | held | HELD | 3.1 |
| [69000195](69000195/README.md) | Miller Cabin | Jackson | `957e28a4-bf4c-4ea8-a4b6-e39cfcba0fe2` | held | HELD | 2.7 |
| [73000226](73000226/README.md) | Old Faithful Inn | West Thumb | `f9a3289a-1ac3-4dfb-baa1-28a546401788` | held | HELD | 3.0 |
| [78002834](78002834/README.md) | St. John's Episcopal Church and Rectory | Jackson | `9792a9f7-9e03-4531-a0a9-d2083cbf78ab` | held | HELD | 3.3 |
| [80004055](80004055/README.md) | Chapel of the Transfiguration | Moose | `f60c916f-5ea9-46fc-8310-2fb8beb7b770` | finished | PASS | 3.5 |
| [82001720](82001720/README.md) | Madison Museum | Madison Junction | `0749e5d3-a558-4245-b12f-28fc448135ad` | finished | PASS | 3.5 |
| [83003365](83003365/README.md) | Huckleberry Mountain Fire Lookout | Teton National Forest | `641e6feb-c1eb-454e-8012-748a4accbd75` | finished | PASS | 3.6 |
| [90000149](90000149/README.md) | Squirrel Meadows Guard Station | City Unavailable | `61c5f44b-6747-4893-a583-9a5f999c724f` | held | HELD | 3.5 |
| [90000616](90000616/README.md) | Murie Residence | Moose | `fd32b8c2-b905-4afe-bead-4bf06a4f95a7` | held | HELD | 3.2 |
| [90000617](90000617/README.md) | String Lake Comfort Station | Moose | `4b1b9b6f-17f3-4b14-ba98-a56ef242c524` | finished | PASS | 3.6 |
| [90000619](90000619/README.md) | Moose Entrance Kiosk | Moose | `1effce28-35ef-4ee5-b6d4-1421ae6d5e49` | finished | PASS | 3.7 |
| [90000620](90000620/README.md) | Jackson Lake Ranger Station | Moose | `7d21693b-7a33-4547-9635-1d517916d7ff` | finished | PASS | 3.6 |
| [90000622](90000622/README.md) | Brinkerhoff, The | Moose | `96a52a8c-0693-4642-9ac5-59c6119002fe` | finished | PASS | 3.5 |
| [90000889](90000889/README.md) | Gap Puche Cabin | Kelly | `5e20167a-2965-405b-b8d5-3d0c93b5ec8e` | held | HELD | 3.2 |
| [91000637](91000637/README.md) | Lake Hotel | Yellowstone National Park (YELL) | `4bae4796-29ff-468e-8cb8-15af014eba8d` | held | HELD | 3.3 |
| [95001075](95001075/README.md) | Van Vleck House and Barn | Jackson | `9f5633d2-7a19-413b-ae1f-02b89bb69b87` | held | HELD | 3.0 |
| [98001024](98001024/README.md) | Death Canyon Barn | Moose | `2f9e4c4b-9b4b-4a49-a218-12f1d02ae440` | held | HELD | 3.4 |
| [98001028](98001028/README.md) | Double Diamond Dude Ranch Dining Hall | Moose | `35034e1c-883a-4b8d-a8b0-19933f354421` | held | HELD | 2.7 |
| [98001032](98001032/README.md) | Jenny Lake Boat Concession Facilities | Moose | `026adf13-e8f4-498d-ac2b-937db18d89f0` | held | HELD | 3.5 |
| [98001033](98001033/README.md) | Jenny Lake CCC Camp NP-4 | Moose | `383ef1ad-6b42-4eb7-882f-fbf7f4fbaf66` | held | HELD | 3.3 |
| [98001035](98001035/README.md) | Manges Cabin | Moose | `61de2795-3633-4114-8a75-e3bf00870a03` | held | HELD | 3.1 |
| [98001036](98001036/README.md) | Snake River Land Company Residence and Office | Moose | `b20875dc-a9fc-4942-bf72-160eae096ce3` | held | HELD | 3.1 |
| [98001041](98001041/README.md) | Ramshorn Dude Ranch Lodge | Moose | `b9abef8d-55c8-420e-a64d-eb6a0fe553cc` | held | HELD | 3.2 |
| [98001042](98001042/README.md) | Triangle X Barn | Moose | `85cc7cc3-be6c-4bfc-bbfa-449f4b5f46bd` | held | HELD | 2.9 |
| [98001043](98001043/README.md) | Upper Granite Canyon Patrol Cabin | Moose | `ee15cfd0-0d5e-44e1-a930-234f1cbf2dcc` | held | HELD | 3.4 |
| [99001507](99001507/README.md) | Wort Hotel | Jackson | `9fa3689b-8fdd-48d0-a0fb-f04185ba46b5` | held | HELD | 3.1 |

## Census refs without a sculpt script yet

- 03001250 George Washington Memorial Park — status unmatched, held: site: tier S, never forced into a building footprint
- 04001089 Snake River Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100005445 Darwin Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100007949 Bridge over Snake River-Structure DEY — status unmatched, held: structure: tier S, never forced into a building footprint
- 100012032 Wilson Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 15000190 Hardeman Barns — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 69000016 Menor's Ferry — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 73000225 Cunningham Cabin — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 75000216 Leek's Lodge — status unmatched, held: held-unmatched demolished: Leek's Lodge burned 1998, removed from NRHP 2014-04-15, site now Leeks Marina; top candidate is present-day marina building, no model (footprintProblem demolished)
- 80004056 Rosencrans Cabin Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82001839 Old Faithful Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85001416 Lake Fish Hatchery Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 90000610 Jenny Lake Ranger Station Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 90000611 4 Lazy F Dude Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 90000612 Kimmel Kabins — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 90000613 White Grass Dude Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 90000614 White Grass Ranger Station Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 90000615 AMK Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 90000618 Leigh Lake Ranger Patrol Cabin — status unmatched, held: held-unmatched: Leigh Lake Ranger Patrol Cabin extant but absent from Overture 2026-12-16.0, no building within 600m of NRHP point in statewide extract, zero candidates (footprintProblem missing); revisit newer release/hand-digitised footprint
- 90000621 Administrative Area Historic District, Old — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 90000623 Chambers, Andy, Ranch Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 90000624 Bar B C Dude Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97000495 Mormon Row Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 98001023 Cascade Canyon Barn — status unmatched, held: held-unmatched: Cascade Canyon Barn, 0 candidates in match data, no footprint/anchor to root in, nomination gives no plan dimensions (footprintProblem missing)
- 98001029 Highlands Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 98001031 Hunter Hereford Ranch Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 98001034 Lucas, Geraldine Homestead--Fabian Place Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 98001037 Moran Bay Patrol Cabin — status unmatched, held: held-unmatched demolished: Moran Bay Patrol Cabin destroyed in forest fire 2000; only candidate is Death Canyon Barn at copied/wrong location, no model (footprintProblem demolished)
- 98001039 Murie Ranch Historic District                                                                                            — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
