# Jerome County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-jerome-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 64 · sculpt scripts: 47 · packages built: 47 · package failures: 0 · census refs without sculpt: 17
- Index counts: `{"entries": 64, "finished": 15, "held": 32, "queued": 0, "unmatched": 17, "publishableRefs": 15}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100005364](100005364/README.md) | Greenwood School | Hazelton | `1dc12440-367d-48b5-9f2b-ead634917e58` | held | held | — |
| [78001069](78001069/README.md) | Jerome National Bank | Jerome | `31dda6a1-7c06-4ced-aaa4-4aebba78b095` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4/3.5/4/3.5 = 3.70'}] |
| [83002299](83002299/README.md) | Allton Building | Jerome | `6d0be489-ac5b-4af1-b846-9da7d90db34b` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [83002302](83002302/README.md) | Silbaugh, W. H., House | Jerome | `5de13401-afd2-4a41-a4b6-92bb4e377788` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3/4 = 3.50'}] |
| [83002303](83002303/README.md) | Spencer, Edward S., House and Garage and the Fred Nelson Barn | Jerome | `281c966a-5351-4990-bd99-24fc3621f3f8` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3/3.5/3/3.5 = 3.30'}, {'label': 'Final', 'scores': '3.5/4/3.5/3/3.5 = 3.50'}] |
| [83002304](83002304/README.md) | Stevens, Arnold, House | Jerome | `84216854-5948-4764-8227-49a5505e9220` | finished | PASS | [{'label': 'Final', 'scores': '3.5/2.5/3/3.5/3.5 = 3.20'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [83002305](83002305/README.md) | Stickel, John, House | Jerome | `d8171fcc-6755-487a-a8fd-460397290942` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3.5/3.5/3.5 = 3.70'}] |
| [83002307](83002307/README.md) | Thomason Rice Barn | Jerome | `e92c5bbd-c151-4d49-a869-62015ec4266b` | held | HELD | [{'label': 'Final', 'scores': '4/4/4/3/2 = 3.40'}] |
| [83002309](83002309/README.md) | Van Hook, Jay, Potato Cellar | Jerome | `29e0b7bc-ae8d-40ff-99d2-08c9c4ae1181` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3.5/3/3 = 3.20'}, {'label': 'Final', 'scores': '3.5/4/3.5/3/3 = 3.40'}] |
| [83002310](83002310/README.md) | Van Wagener, Jacob B., Barn | Jerome | `6608682c-01ed-4a7e-8dab-d2ef02efcf4d` | held | held | — |
| [83002311](83002311/README.md) | Van Wagener, Jacob B., Caretaker's House | Jerome | `ec4fbfe4-2a8b-44f6-9cd6-d2e674863ca2` | held | HELD | [{'label': 'Final', 'scores': '4/3.5/3.5/3/2 = 3.20'}] |
| [83002313](83002313/README.md) | Vineyard, Charles C., House | Eden | `d17714ba-c57e-4e4d-9e85-f36e4400ab25` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3.5/3/2.5 = 3.10'}] |
| [83002314](83002314/README.md) | Vipham, Thomas, House | Jerome | `e1464593-321d-4a20-bebb-9bdddd14f372` | held | HELD | [{'label': 'Final', 'scores': '4/3.5/4/4/2 = 3.50'}] |
| [83002315](83002315/README.md) | Weigle, William, House and Water Tank | Jerome | `0122f91b-a81e-45d3-83e4-a4baf1e2b483` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3/3/3/3.5 = 3.20'}, {'label': 'Final', 'scores': '3.5/4/3.5/3/3.5 = 3.50'}] |
| [83002316](83002316/README.md) | Webster, Archie, House | Jerome | `33c4fba6-6f79-416c-af1f-8c11a0990967` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3.5/3/2 = 3.00'}] |
| [83002317](83002317/README.md) | Barnes, Tom, Barn | Jerome | `57ccc7c8-acc8-4c22-9869-29f85995b08a` | held | HELD | [{'label': 'Final', 'scores': '4/4/4/3/2 = 3.40'}] |
| [83002318](83002318/README.md) | Bethune-Ayres House | Jerome | `bf566a24-639c-4463-8e15-8839679e83e3` | finished | PASS | [{'label': 'Final', 'scores': '4/3.5/3.5/3/3.5 = 3.50'}] |
| [83002319](83002319/README.md) | Blessing, Carl, Outbuildings | Jerome | `1eb120bf-2827-4bb8-ad1c-c5883b389c83` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [83002322](83002322/README.md) | Brick, Frank J., House | Jerome | `529f2129-fa44-4346-a50d-9dc841fb099c` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/3/3 = 3.20'}, {'label': 'Final', 'scores': '4/4/4/3/3 = 3.60'}] |
| [83002323](83002323/README.md) | Callen, Dick, House | Jerome | `0056a17c-34a7-4e36-9c95-6fe1aab239db` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [83002324](83002324/README.md) | Cooke, E. V., House | Jerome | `fa75e363-dc3b-4818-bfdf-c0c10d075b74` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [83002325](83002325/README.md) | Daniels, O. J., House | Jerome | `69870588-a3b9-41f8-ac6b-ee65e4a2b330` | held | HELD | 2.6 |
| [83002326](83002326/README.md) | Doughty, George V., House and Garage | Jerome | `103e1604-456b-44e7-bd6c-c10fd77ab64f` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/3/3 = 3.20'}, {'label': 'Final', 'scores': '4/4/4/3/2 = 3.40'}] |
| [83002327](83002327/README.md) | Schmerschall, John F., House | Jerome | `98906d7e-d157-47fd-85a2-6186159de4ff` | held | HELD | [{'label': 'Final', 'scores': '2/3/3/3/2 = 2.60'}] |
| [83002328](83002328/README.md) | Ricketts, Julian T., House | Jerome | `50baf3bb-d5a3-4431-90b1-45d82a6c76c8` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/2 = 3.00'}] |
| [83002332](83002332/README.md) | Newman, J. W. and Rachel, House and Bunkhouse | Jerome | `e0a47278-1ffe-4abe-a097-ccaa0e522901` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/3/3 = 3.20'}, {'label': 'Final', 'scores': '4/4/4/3/3 = 3.60'}] |
| [83002333](83002333/README.md) | Mandl, Joseph, House | Jerome | `f2c25be6-d9af-4862-a9aa-1731f7e4e53e` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}] |
| [83002334](83002334/README.md) | Lee, J.O., Honey House | Jerome | `6e1402b6-eaf7-468f-b26a-488669a7d151` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/2 = 3.00'}] |
| [83002335](83002335/README.md) | Lee, J. O., House | Jerome | `a4edc00f-9aef-465e-b3b0-dc62d0c446b2` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}] |
| [83002337](83002337/README.md) | Laughlin, Ben, Water Tank House-Garage | Jerome | `035c201a-6a3e-4827-9dc6-884c792a8ff4` | held | HELD | 2.6 |
| [83002338](83002338/README.md) | Jerome Cooperative Creamery | Jerome | `32a99c9e-87d9-434f-931b-ec57a61cad8c` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/3/3 = 3.40'}, {'label': 'Final', 'scores': '4/4/4/3/3 = 3.60'}] |
| [83002339](83002339/README.md) | Jerome First Baptist Church | Jerome | `70e05b0e-ce27-4b85-905c-f6a46a8b62e3` | held | HELD | [{'label': 'Final', 'scores': '4/4/3/3/2 = 3.20'}] |
| [83002342](83002342/README.md) | Kehrer, Thomas J., House | Jerome | `66c129ed-064d-4106-9686-214969d56231` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [83002343](83002343/README.md) | Kelley, Marion and Julia, House | Hazelton | `a5febd49-d344-41a0-b26c-a06038bbd057` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2/2 = 2.60'}] |
| [83002344](83002344/README.md) | Jerome City Pump House | Jerome | `854ea9ba-a546-44b9-856f-d6297e2c6b68` | finished | PASS | 3.6 |
| [83002345](83002345/README.md) | Huer Well House/Water Tank | Jerome | `ca69d2ee-1e66-42b2-83b4-07aeb7444a68` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [83002346](83002346/README.md) | Havens, Bert and Fay, House | Hazelton | `64ca27e7-e52e-49b9-8a1e-128028d47cfc` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [83002347](83002347/README.md) | Gregg, Edward M., Farm | Jerome | `23669f4c-8921-4272-9823-ab4992543b06` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/3 = 3.20'}, {'label': 'Final', 'scores': '4/4/3/3/3 = 3.40'}] |
| [83002348](83002348/README.md) | Graves, Lulu, Farm | Jerome | `68ad5954-0769-409b-a249-ca2d6d80e321` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Final', 'scores': '4/4/3/3/3 = 3.40'}] |
| [83002349](83002349/README.md) | Goff, Hugh and Susie, House | Jerome | `389ab128-0346-4481-b281-8c1cb4c56e5d` | finished | PASS | 3.8 |
| [83002350](83002350/README.md) | Gleason, F. C. House | Jerome | `db190d7b-ada0-47cb-bfa0-8908dd5f25ad` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2/2 = 2.60'}] |
| [83002352](83002352/README.md) | Falls City School House | Jerome | `20e548e2-f31b-46f7-a42c-9b6527206963` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/3/4 = 3.80'}] |
| [83002354](83002354/README.md) | Epperson, George, House | Jerome | `6cf830b8-5138-4bc0-b54c-57126f93635e` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [83003579](83003579/README.md) | Canyonside School | Jerome | `a6bbaf67-9dd8-420b-a446-854f6ed8b61d` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/3/4 = 3.80'}] |
| [83004211](83004211/README.md) | Cook, William H., Water Tank House | Jerome | `b8da6dc6-4b67-4e08-b195-dff061eaf58e` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/3/4 = 3.60'}] |
| [87001600](87001600/README.md) | Jerome County Courthouse | Jerome | `fc6c1ece-dde1-4a63-af62-c54033e84c32` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [91000459](91000459/README.md) | Hazelton Presbyterian Church | Hazelton | `1279a9fd-e6ba-4b18-bd96-08f6db5fa64b` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |

## Census refs without a sculpt script yet

- 72000442 Caldron Linn — status unmatched, held: site: tier S, never forced into a building footprint
- 79000791 Minidoka Internment National Monument — status unmatched, held: site: tier S, never forced into a building footprint
- 83002300 Shepard, L. Fay, House — status unmatched, held: no defensible footprint: nearest candidate 370.3m score 0.0
- 83002301 Shoshone Falls Power Plant Caretaker's House — status unmatched, held: no defensible footprint: nearest candidate 72.2m score 18.6
- 83002306 Sugarloaf School — status unmatched, held: no defensible footprint: nearest candidate 81.2m score 0.0
- 83002308 Tooley, Don, House — status unmatched, held: no defensible footprint: nearest candidate 272.9m score 0.0
- 83002312 Veazie, William T. and Clara H., House — status unmatched, held: site: tier S, never forced into a building footprint
- 83002320 Bothwell, James, Water Tank House — status unmatched, held: no defensible footprint: nearest candidate 10.4m score 29.6
- 83002321 Bower, Charles, House — status unmatched, held: no defensible footprint: nearest candidate 418.4m score 0.0
- 83002329 Osborne, Jessie, House — status unmatched, held: no defensible footprint: nearest candidate 461.5m score 0.0
- 83002330 Quay, Greer and Jennie, House — status unmatched, held: no defensible footprint: nearest candidate 355.2m score 0.0
- 83002331 North Side Canal Company Slaughter House — status unmatched, held: no defensible footprint: nearest candidate 39.8m score 0.2
- 83002336 Lawshe, George, Well House — status unmatched, held: no defensible footprint: nearest candidate 11.9m score 28.1
- 83002340 Johnson, Edgar, House — status unmatched, held: no defensible footprint: nearest candidate 33.3m score 6.7
- 83002341 Keating, Clarence, House — status unmatched, held: no defensible footprint: nearest candidate 18.4m score 21.6
- 83002351 Fry, Merrit, Farm — status unmatched, held: no defensible footprint: nearest candidate 46.3m score 0.0
- 83002353 Erdman, G. H., House — status unmatched, held: no defensible footprint: nearest candidate 171.0m score 0.0
