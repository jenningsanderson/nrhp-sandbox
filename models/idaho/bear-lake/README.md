# Bear Lake County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-bear-lake-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 92 · sculpt scripts: 83 · packages built: 83 · package failures: 0 · census refs without sculpt: 9
- Index counts: `{"entries": 92, "finished": 49, "held": 34, "queued": 0, "unmatched": 9, "publishableRefs": 49}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [72000436](72000436/README.md) | Bear Lake Stake Tabernacle | Paris | `9e398b97-0586-4cf9-848f-9a6d972c440c` | finished | PASS | [{'label': 'Re-Judge', 'scores': 'steepened nave ridge to 15.2 m and tower cap to a steep spire with gablets, corner/central finials and clock discs; round-arched windows both levels and belfry; stepped buttresses. Saved as rounds/stage-5.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).'}, {'label': 'Final', 'scores': '4/4/3/4/4 = 3.80'}] |
| [76000668](76000668/README.md) | Nelson, Wilhelmina, House and Cabins | St. Charles | `7bf2b234-13bf-436e-a713-5c6dead16b8f` | held | HELD | [{'label': 'Re-Judge', 'scores': 'two eave-cut dormer gables rebuilt at dominating scale (2.7 m wide, window half in wall/half in dormer); paired sash added; plinth muted/demoted. Identity cap remains identity-based (outline 37 m away unproven); cabins not fabricated outside the outline. Saved as rounds/stage-5.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).'}, {'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [77000454](77000454/README.md) | Bear Lake County Courthouse | Paris | `1c96c813-9658-48cf-96ea-31951e3383a8` | held | HELD | [{'label': 'Final', 'scores': '4/4/4/4/3 = 3.80'}] |
| [78001046](78001046/README.md) | Bagley, John A., House | Montpelier | `c81c2c24-2987-4ace-b7b9-e764f5e1d7da` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}] |
| [78001048](78001048/README.md) | Montpelier Odd Fellows Hall | Montpelier | `6a20c395-b813-46f0-880a-90d3d140b72b` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/3 = 3.20'}, {'label': 'Final', 'scores': 'merged-strip plinth quieted further (0.35 to 0.12 m, ground tone, tightened toward the hall); side/end walls given cut-stone reading (ashlar coursing, corner quoins, water table, end pilasters, rear lower sash) and pediment apex lowered toward documented height. Saved as rounds/stage-6.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).'}, {'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}] |
| [82000258](82000258/README.md) | Allred, Ezra, Bungalow | Paris | `e3f95a20-a0ba-4c66-aa02-95dc8f669db9` | finished | PASS | 3.8 |
| [82000259](82000259/README.md) | Allred, Ezra, Cottage | Paris | `2e31a4a6-8f00-4ccf-b679-72f6743f78dc` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/3/4 = 3.60'}] |
| [82000260](82000260/README.md) | Ashley, George, Sr., House | Paris | `882960bd-c50d-4cef-9418-778b041f2e3d` | held | HELD | [{'label': 'Re-Judge', 'scores': 'equal wings compacted and raised (eave 5.3 m, ridges 8.35 m) around taller entrance tower; jerkin dormer, pointed windows, spindle bands/brackets enlarged. Saved as rounds/stage-5.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).'}, {'label': 'Final', 'scores': '3/4/3/3/3 = 3.20'}, {'label': 'Final', 'scores': '3/3/4/4/3 = 3.40'}] |
| [82000261](82000261/README.md) | Ashley, Dr. George, House | Paris | `92888a0b-afd3-4ee2-ac94-c14bf60743d4` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/3/2 = 3.00'}] |
| [82000262](82000262/README.md) | Bear Lake Market | Paris | `5cac8a04-4080-4acb-85a9-4383c0880b8f` | finished | PASS | [{'label': 'Re-Judge', 'scores': 'both sections inset to 10.2 m documented depth on the Main St frontage; merged rear outline remainder demoted to 0.4 m muted plinth; parapet/cornice bands added. Saved as rounds/stage-5.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).'}, {'label': 'Final', 'scores': '3/4/3/3/3 = 3.20'}, {'label': 'Final', 'scores': 'merged rear plinth quieted further (0.40 to 0.12 m, ground tone, tightened to the block, base band lowered/ground-toned); side/end walls given brick reading (deeper red wall, grooved-brick trim, coursing bands, outset end pilasters, south lower and north upper end sash). Saved as rounds/stage-6.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).'}, {'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
| [82000263](82000263/README.md) | Beck Barns and Automobile Storage | Paris | `e4399f3d-321f-45fc-b974-392d4c4a4f6d` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/3/3 = 3.20'}, {'label': 'Final', 'scores': '3/3/4/4/3 = 3.40'}] |
| [82000264](82000264/README.md) | Bishop West Barn | Paris | `f96c968d-047a-4b84-b4b8-1b3ad324e570` | finished | PASS | 3.6 |
| [82000265](82000265/README.md) | Browning Block | Paris | `8fbf19e8-27cd-4fc2-be27-297d16e71d62` | finished | PASS | 3.8 |
| [82000266](82000266/README.md) | Budge Cottage | Paris | `fc402739-d45a-4d0e-bf2f-c268a90806d1` | finished | PASS | [{'label': 'Re-Judge', 'scores': 'cabin aligned to the rotated outline axis and inset at documented scale with the oversize remainder demoted to a 0.4 m muted footprint plinth; stone foundation, bed molding, corner framing. Saved as rounds/stage-5.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).'}, {'label': 'Final', 'scores': '4/4/4/3/3 = 3.60'}] |
| [82000267](82000267/README.md) | Budge, Alfred, House | Paris | `c7923bef-2d28-450a-8afe-dac4b3b974bc` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}] |
| [82000268](82000268/README.md) | Budge, Julia, House | Paris | `0e7b479a-592e-40e3-8013-1f1a4d2c3858` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Final', 'scores': '3/3/4/4/3 = 3.40'}] |
| [82000269](82000269/README.md) | Cole House | Paris | `f326c581-b1e5-4df6-9ae6-8cfe2726bdb3` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/3/4 = 3.60'}] |
| [82000270](82000270/README.md) | Cook, Joseph, House | Paris | `5f849bc7-7feb-44de-9ce7-9c5b567d39d3` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}, {'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}] |
| [82000271](82000271/README.md) | Davis, E. F., House | Paris | `f7c40a91-1119-4f98-8f8e-7af6e3f8b408` | finished | PASS | [{'label': 'Re-Judge', 'scores': 'core/ell/rear roof ridges differentiated (6.1/4.95/4.6/4.55 m) so junctions read; chimneys slimmed to 0.55 m and seated; hip porches enlarged with columns/rails; central window + covered panels. Saved as rounds/stage-5.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).'}, {'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Final', 'scores': '4/3/4/4/3 = 3.60'}] |
| [82000272](82000272/README.md) | Grunder Cabin and Outbuildings | Paris | `e7c6594b-353e-4372-a9be-5e1f74b34995` | finished | PASS | 3.6 |
| [82000273](82000273/README.md) | Hoffman Barn | Paris | `7c0328b6-d761-4150-a734-0e92ca4d6f65` | held | HELD | [{'label': 'Final', 'scores': '4/4/4/3/3 = 3.60'}] |
| [82000274](82000274/README.md) | Hoge, Walter, House | Paris | `32dc8297-f109-45a9-ae35-f595c955cf85` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/3/4 = 3.40'}, {'label': 'Final', 'scores': 'bay sheet glazing replaced by three documented 2/2 sash with coffered aprons and cap brackets; stucco walls articulated with water table, floor strings, corner quoins and paired brackets under the mansard eave and on both end walls. Saved as rounds/stage-6.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).'}, {'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}] |
| [82000275](82000275/README.md) | Hotel Paris | Paris | `0985f173-a19c-4947-b6e3-9145a1d3ec54` | finished | PASS | 3.8 |
| [82000276](82000276/README.md) | Hulme, Amos, Barn | Paris | `f8670b05-c989-4bfe-ab61-21d2adda9f16` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/4/3 = 3.60'}] |
| [82000277](82000277/README.md) | Innes, Thomas, House | Paris | `c76bdb83-4b6f-4100-bcce-9fd95dadcff2` | finished | PASS | 3.8 |
| [82000278](82000278/README.md) | Jaussi Bungalow | Paris | `c8c7502b-c36f-454e-91fa-2f169be63bcc` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/4 = 3.40'}, {'label': 'Final', 'scores': '4/3/4/4/3 = 3.60'}] |
| [82000279](82000279/README.md) | LDS Seminary | Paris | `8c71e628-1f76-4115-ba7b-cc0ee89166bc` | finished | PASS | 3.8 |
| [82000280](82000280/README.md) | LDS Stake Office Building | Paris | `8106f7ed-6193-457d-aed6-ae8d3e9aa882` | finished | PASS | 3.6 |
| [82000281](82000281/README.md) | Law, Oren, House and Outbuildings | Paris | `09332329-b012-41b7-b56d-83ab49ed9c1d` | finished | PASS | 3.6 |
| [82000282](82000282/README.md) | Lewis Barn | Paris | `91926715-9365-4115-a8b8-c24abbec395a` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/3/4 = 3.40'}, {'label': 'Final', 'scores': '4/3/3/4/4 = 3.60'}] |
| [82000283](82000283/README.md) | Linvall, J. L., House and Outbuilding | Paris | `a8a787c9-3b73-4fa5-ab6d-b846da37241b` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [82000285](82000285/README.md) | Low, Morris, Bungalow | Paris | `2363049e-ce20-4c5e-9a1a-3fbce745ef0e` | finished | PASS | 3.6 |
| [82000286](82000286/README.md) | Old LDS Tithing/Paris Post Building | Paris | `7363d788-a671-43d8-be30-b9f5625f0329` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/4 = 3.40'}, {'label': 'Final', 'scores': '3/4/3/4/4 = 3.60'}] |
| [82000288](82000288/README.md) | Paris Lumber Company Building | Paris | `0ea5d5dd-80a0-419f-b391-d90b978b2131` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [82000289](82000289/README.md) | Paris Photo Studio | Paris | `d2c6b42c-3bf7-48e7-8120-7c4989af4881` | held | HELD | [{'label': 'Final', 'scores': '4/4/3/3/1 = 3.00'}] |
| [82000291](82000291/README.md) | Pendrey Drug Store Building | Paris | `5cac8a04-4080-4acb-85a9-4383c0880b8f` | held | HELD | [{'label': 'Final', 'scores': '4/4/3/4/1 = 3.20'}] |
| [82000292](82000292/README.md) | Poulson, Jim, House | Paris | `e3ba4c0a-8ced-4dc1-b342-c1a83fe1ff48` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/2 = 3.00'}] |
| [82000293](82000293/README.md) | Price, Dan, House | Paris | `083058dd-8fc6-4974-a843-9e2e14556496` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [82000294](82000294/README.md) | Price, Joe, House | Paris | `d0873d0b-87b8-47e9-9f53-d98582886f9c` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [82000295](82000295/README.md) | Price, Robert, House | Paris | `cd4298f8-493f-41d5-a663-d3807042c566` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [82000296](82000296/README.md) | Rich-Grandy Cabin | Paris | `52fc3e9c-6c66-4fa4-9c62-9112d7f1f935` | finished | PASS | 3.8 |
| [82000297](82000297/README.md) | Rich, Landon, House | Paris | `d1ae4960-66d5-4457-8fa4-e08f550c95c7` | finished | PASS | 3.6 |
| [82000298](82000298/README.md) | Rich, William L., House | Paris | `145e496a-7584-4c05-992a-111e947c1f02` | finished | PASS | 3.6 |
| [82000300](82000300/README.md) | Rogers, Frederick, House | Paris | `edcbc3a8-0d5a-4616-8eb6-f985e5e8b752` | finished | PASS | 3.6 |
| [82000301](82000301/README.md) | Shepherd, Earl, Bungalow | Paris | `e6c62e54-97af-4c67-9dc0-6dfcda67b8ce` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/2 = 3.00'}] |
| [82000302](82000302/README.md) | Shepherd, Ted, Cottage | Paris | `58c2d524-f59f-4b12-85e6-b81f71d602e1` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [82000304](82000304/README.md) | Shepherd Hardware | Paris | `5cac8a04-4080-4acb-85a9-4383c0880b8f` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/2 = 3.0'}] |
| [82000305](82000305/README.md) | J. R. Shepherd House | Paris | `fd688841-e820-4598-8213-d9ee777be0de` | finished | PASS | 3.6 |
| [82000306](82000306/README.md) | Les and Hazel Shepherd Bungalow | Paris | `60a1b864-b965-49a6-bd47-1d379fbaf90e` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.8'}] |
| [82000307](82000307/README.md) | Thomas Sleight Cabin | Paris | `645aa54e-39f1-43e6-8f35-cfd51b851215` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/2 = 3.0'}] |
| [82000308](82000308/README.md) | Thomas Smedley House | Paris | `fdcf65af-4893-4df8-bfd2-e22967dd8f65` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.8'}] |
| [82000309](82000309/README.md) | George Spencer House | Paris | `35db7f0b-7516-4120-a823-dd0985c360a9` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.0'}] |
| [82000310](82000310/README.md) | Henry Stoker House and Outbuildings | Paris | `8e001bd5-b96d-4aa4-973d-f65b04e85fe1` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/3/4 = 3.6'}] |
| [82000311](82000311/README.md) | John Sutton House | Paris | `26ad0f32-0bd9-4fde-8a30-67ec60353d80` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/3/4 = 3.6'}] |
| [82000312](82000312/README.md) | Arthur Taylor House | Paris | `1e0617fb-202f-4310-b180-0a4d40275d6d` | finished | PASS | [{'label': 'Final', 'scores': '3/3/4/4/4 = 3.6'}] |
| [82000313](82000313/README.md) | Telephone Company Bungalow | Paris | `1ad2f863-9e96-495a-8cf3-17b0ccb2f288` | finished | PASS | [{'label': 'Final', 'scores': '3/4/4/3/4 = 3.6'}] |
| [82000314](82000314/README.md) | Jacob Tueller Jr. House | Paris | `df69d243-5583-49ed-bf18-576dc9c00912` | finished | PASS | [{'label': 'Final', 'scores': '3/4/4/3/4 = 3.6'}] |
| [82000315](82000315/README.md) | Jacob Tueller Sr. House | Paris | `9c6a0170-2a9f-43ca-8484-931ea5f277e5` | finished | PASS | 3.6 |
| [82000316](82000316/README.md) | Wallentine Farmstead | Paris | `c8f707c7-8371-4cbe-bdbd-5df77883d653` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/3/4 = 3.6'}] |
| [82001888](82001888/README.md) | James Collings Jr. House | Paris | `d3c12de5-3fb8-41e4-9c0c-aaef710a682c` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/4/4 = 3.6'}] |
| [82004938](82004938/README.md) | Arthur Pendrey Cottage | Paris | `2c37e34e-a32d-407d-bdd5-60e14f9ec446` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.0'}] |
| [82004939](82004939/README.md) | Sam Athay House | Paris | `3c5a18b5-8150-4459-93ec-36d1b57c0779` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.0'}] |
| [82004940](82004940/README.md) | Joseph Rich Barn | Paris | `df644215-11e9-4b03-9f5b-e77a2855cfcb` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/4/4 = 3.6'}] |
| [83000260](83000260/README.md) | Taft Budge Bungalow | Paris | `a9c9d3c0-6e97-4bb6-a9e7-a89ebb49060b` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/4 = 3.4'}, {'label': 'Final', 'scores': '3/3/4/4/4 = 3.6'}] |
| [83000261](83000261/README.md) | Russell Clayton Bungalow | Paris | `16c9ffb9-3f49-44f7-ab37-09110762e3e8` | held | HELD | [{'label': 'Final', 'scores': '3/4/4/3/2 = 3.2'}] |
| [83000262](83000262/README.md) | Grimmett, John, Jr., House and Outbuildings | Paris | `0363d4ac-dd33-4437-87ea-bfe0727409ce` | finished | PASS | 3.6 |
| [83000263](83000263/README.md) | Grimmett, Orson, Bungalow | Paris | `92888a0b-afd3-4ee2-ac94-c14bf60743d4` | held | PASS | — |
| [83000264](83000264/README.md) | Innes, Kate, House | Paris | `1dc0fdf1-5a47-4cd5-a393-0d13cfeddfd2` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}] |
| [83000265](83000265/README.md) | Kelsey, Robert, Bungalow | Paris | `ea5e1260-bddc-487d-9fec-b1e5124984e5` | finished | PASS | 4.0 |
| [83000266](83000266/README.md) | Latham Bungalow | Paris | `32432a4e-4027-4b8e-8720-990f8673a37d` | finished | PASS | 3.8 |
| [83000267](83000267/README.md) | Lewis Bungalow | Paris | `6555da11-b4ab-4488-94f2-9ca0c00fa90d` | finished | PASS | [{'label': 'Final', 'scores': '3/3/4/4/4 = 3.60'}] |
| [83000268](83000268/README.md) | Lewis, Fred, Cottage | Paris | `fe11418d-ddac-4dd0-b988-eac9dc638690` | finished | PASS | 3.6 |
| [83000269](83000269/README.md) | Nye, James, House | Paris | `16c9ffb9-3f49-44f7-ab37-09110762e3e8` | held | PASS | [{'label': 'Final', 'scores': '4/3/4/4/4 = 3.80'}] |
| [83000270](83000270/README.md) | Pendrey, Joe and Zina, Bungalow | Paris | `a5b5b086-9b3f-4247-8170-4b97ac6fc667` | finished | PASS | 3.8 |
| [83000271](83000271/README.md) | Preston Bungalow | Paris | `0ab4865d-ae3c-4b5b-a2bc-af3a14d67efe` | finished | PASS | 3.6 |
| [83000272](83000272/README.md) | Price, Fred, Bungalow | Paris | `5a45137c-7ac6-46da-94c4-d87385bfd84b` | finished | PASS | 3.6 |
| [83000273](83000273/README.md) | Price, Herber, Bungalow | Paris | `3ea85fd7-f4d8-493d-b999-c3ae37031252` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/4/4 = 3.80'}] |
| [83000274](83000274/README.md) | Shepherd Bungalow | Paris | `0e7b479a-592e-40e3-8013-1f1a4d2c3858` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/4/2 = 2.80'}] |
| [83000275](83000275/README.md) | Stucki, J. U., House and Outbuildings | Paris | `31557e10-1cda-4f34-886a-876fec2de475` | finished | PASS | 3.6 |
| [83000276](83000276/README.md) | Taylor's Candy Factory | Paris | `b1e7c153-41f4-466d-8350-a02ac2d4f2c1` | finished | PASS | [{'label': 'Final', 'scores': '3/4/4/4/3 = 3.60'}] |
| [91000460](91000460/README.md) | Ream, William and Nora, House | Dingle | `b1453d22-dae6-4324-b531-9a0d91450b68` | finished | PASS | 3.6 |
| [98001171](98001171/README.md) | Georgetown Relief Society Hall | Georgetown | `7fcecabc-9075-4074-87a5-52863fff0c91` | finished | PASS | 3.8 |
| [99000417](99000417/README.md) | Scofield, Anna Nielsen, House | Fish Haven | `d8635b5c-2ab5-4e71-8323-c36392390116` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/4/2 = 3.40'}] |

## Census refs without a sculpt script yet

- 78001047 Montpelier Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82000284 Linvall, Robb, House — status unmatched, held: no defensible footprint: nearest candidate 172.8m score 0.0
- 82000287 Paris Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 82000290 Paris Public School — status unmatched, held: no defensible footprint: nearest candidate 28.1m score 11.9
- 82000299 Rogers, Franklin, Bungalow — status unmatched, held: no defensible footprint: nearest candidate 230.4m score 0.0
- 82000303 Sheidigger, John, House and Outbuildings — status unmatched, held: no defensible footprint: nearest candidate 2.8m score 37.2
- 82000317 Weilermann, Gus, House — status unmatched, held: no defensible footprint: nearest candidate 26.3m score 13.7
- 82000318 Wives of Charles C. Rich Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82001889 Keller House and Derick — status unmatched, held: no defensible footprint: nearest candidate 12.0m score 28.0
