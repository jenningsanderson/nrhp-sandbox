# Mohave County, Arizona — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `arizona-mohave-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 64 · sculpt scripts: 55 · packages built: 55 · package failures: 0 · census refs without sculpt: 9
- Index counts: `{"entries": 64, "finished": 9, "held": 46, "queued": 0, "unmatched": 9, "publishableRefs": 9}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03001196](03001196/README.md) | Peach Springs Trading Post | Peach Springs | `4fd51213-2f66-44b2-9aab-358554f37317` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/3/3 = 3.20'}] |
| [03001197](03001197/README.md) | Schoolhouse at Truxton Canyon Training School | Valentine | `7878aa34-5bcc-4c69-b794-47ef9d4281f0` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/4 = 3.40'}] |
| [05001064](05001064/README.md) | Oatman Drug Company Building | Oatman | `9537df2e-1c6a-46ba-b2fa-1d547f11d71c` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/3/4 = 3.80'}] |
| [09000543](09000543/README.md) | John Osterman Gas Station | Peach Springs | `dac02110-c4e2-48d5-8474-0501e777fd51` | held | HELD | [{'label': 'Final', 'scores': '2/3/3/3/2 = 2.60'}] |
| [75000352](75000352/README.md) | Bonelli House | Kingman | `d102372a-64bd-4f57-9fd0-60366c46545f` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/3/4 = 3.60'}] |
| [78000554](78000554/README.md) | Hubbs House | Kingman | `39f4b65f-08b6-4d71-b085-980605c7af00` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [83002988](83002988/README.md) | Durlin Hotel | Oatman | `da8ced14-0e4d-4786-a541-5885e29b022b` | finished | PASS | 3.6 |
| [83002990](83002990/README.md) | Mohave County Courthouse and Jail | Kingman | `b856bdbc-1c76-4808-9851-27edd2d7f020` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/3 = 3.20'}] |
| [83003497](83003497/README.md) | Big House | Moccasin | `3759a3d2-18a7-4b39-8608-cbff5777d02f` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/3/3 = 3.40'}] |
| [84000781](84000781/README.md) | Horse Valley Ranch | Littlefield | `2613fe8b-3999-47b6-9571-b102033a6385` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/4 = 3.40'}] |
| [86001110](86001110/README.md) | Anderson, Max J., House | Kingman | `c1fdc8b8-f197-4c20-a735-e1021b9bc20f` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/1 = 2.60'}] |
| [86001112](86001112/README.md) | Armour and Jacobson Building | Kingman | `bd20d309-1214-4397-b643-efbc9dc56d74` | held | HELD | [{'label': 'Final', 'scores': '4/4/3/3/3 = 3.40'}] |
| [86001114](86001114/README.md) | AT & T Building | Kingman | `a621a70f-775f-4a1e-8412-048f8e34f271` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/4/3 = 3.60'}] |
| [86001115](86001115/README.md) | Blakeley, William G., House | Kingman | `b2a55be8-13d8-4cea-a76a-cdf77957d0c9` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [86001116](86001116/README.md) | Brown, Duff T., House | Kingman | `c8ec88c5-8125-4312-b022-911402660fb6` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/2 = 3.00'}] |
| [86001117](86001117/README.md) | Building at 218 Spring | Kingman | `a614ae00-1056-428d-8ef7-8e310fc890ba` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/3/3 = 3.60'}] |
| [86001118](86001118/README.md) | Carr, Raymond, House | Kingman | `470b82e0-cea9-4ebe-bf4e-41120c080145` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/3/3 = 3.40'}] |
| [86001119](86001119/README.md) | Dennis, Foster S., House | Kingman | `ac0a9f96-37d8-4aa7-bdc3-1566e4db7f34` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}] |
| [86001137](86001137/README.md) | Desert Power & Water Co., Electric Power Plant | Kingman | `549385c3-447d-461f-8fed-f66c4af4905e` | held | HELD | [{'label': 'Final', 'scores': '4/4/3/3/3 = 3.40'}] |
| [86001138](86001138/README.md) | Elk's Lodge No. 468 | Kingman | `58ed4384-1f75-46ec-958d-c210c4cae00d` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/3/4 = 3.80'}] |
| [86001139](86001139/README.md) | Elliott, S. T., House | Kingman | `8c8efb83-94f5-4dc5-953a-b5abba7f1c8e` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/3/3 = 3.20'}] |
| [86001140](86001140/README.md) | Gates, J. M., House | Kingman | `6e521da6-76f6-450e-9772-0a0bb3ed2e7e` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [86001141](86001141/README.md) | Gruninger, W. A., Building | Kingman | `b31730e5-7401-447f-a825-13ea0e1217f9` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [86001142](86001142/README.md) | Gymnasium | Kingman | `bb0bee0e-1593-4ca2-a0c6-f7ca23b269ee` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/3/4 = 3.60'}] |
| [86001143](86001143/README.md) | House at 105 Spring St. | Kingman | `dde46680-eba5-4985-b25b-bd6e6b152a1b` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/2 = 3.00'}] |
| [86001144](86001144/README.md) | House at 809 Grand View | Kingman | `33c7c3df-cf2e-47b8-b15c-aadfb24ff302` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [86001145](86001145/README.md) | House at 527 Pine | Kingman | `c1fdc8b8-f197-4c20-a735-e1021b9bc20f` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2/1 = 2.40'}] |
| [86001146](86001146/README.md) | House at 536 Park | Kingman | `8a5caef8-5aed-4548-afcb-b9cba52d8571` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [86001148](86001148/README.md) | House at 519 Golconda | Kingman | `dc0f2199-5689-41c2-92c2-dc300e17b0e1` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/3/3 = 3.40'}] |
| [86001149](86001149/README.md) | Householder, Ross E., House | Kingman | `5e2aafb2-c06d-482d-a764-bea52fdd011a` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/2 = 2.60'}] |
| [86001150](86001150/README.md) | IOOF Building | Kingman | `491d3224-8653-40ae-bf35-bacb6bf47627` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}] |
| [86001151](86001151/README.md) | Kayser, George R., House | Kingman | `863a4ab7-f90b-4d0b-85c4-351fb65e4f44` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/3/4 = 3.60'}] |
| [86001154](86001154/README.md) | Kingman Grammar School | Kingman | `65b8bd2f-c06c-4cc2-b4bb-afdebc003410` | held | HELD | [{'label': 'Final', 'scores': '2/2/3/3/2 = 2.40'}] |
| [86001156](86001156/README.md) | Little Red School | Kingman | `f2b0fc7e-0cd5-4fd3-a0e3-e3cf03d326c9` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2/2 = 2.60'}] |
| [86001158](86001158/README.md) | Livingston, Dr. David S., House | Kingman | `1a845ced-1c45-454e-9113-7933e3670990` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [86001159](86001159/README.md) | Lovin and Withers Cottages | Kingman | `15ebd069-0bcd-42a2-8de0-a560f2f367be` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [86001161](86001161/README.md) | Lovin & Withers Investment House | Kingman | `4f5316d6-d59e-4c86-beed-13aeeee9aaf1` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2/3 = 2.80'}] |
| [86001162](86001162/README.md) | Lefever House | Kingman | `00889dbd-b60e-4db8-a95c-870d4d92790f` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [86001163](86001163/README.md) | Mahoney, W. P., House | Kingman | `5dd8a9ac-d457-492c-a47e-bb4c7d06d5ca` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}] |
| [86001164](86001164/README.md) | Masonic Temple | Kingman | `eee08939-6b55-4531-8d1b-4097aa7c21ac` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/3/3 = 3.20'}] |
| [86001166](86001166/README.md) | Saint Mary's Catholic Church | Kingman | `5f5432ed-2c70-446f-aa09-2cf026e28777` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/2 = 2.60'}] |
| [86001167](86001167/README.md) | Sargent, Mrs. M. P., House | Kingman | `f3d1ce8e-d597-40d5-a025-34f3c8084f89` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}] |
| [86001168](86001168/README.md) | Sullivan, G. H., Lodging House | Kingman | `f4eb3623-2d67-4ec2-b87c-8a39276159b5` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}] |
| [86001170](86001170/README.md) | Saint John's Methodist Episcopal Church | Kingman | `9984da7b-4642-448e-bcd4-29ac90ec2b6c` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/3/2 = 3.00'}] |
| [86001172](86001172/README.md) | Tyrell House | Kingman | `0cb8d6ea-7294-47a0-8f0c-a241707ea67c` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}] |
| [86001173](86001173/README.md) | US Post Office | Kingman | `7d3e1c94-c343-489b-a7c3-652b5e2227f0` | finished | PASS | 3.6 |
| [86001174](86001174/README.md) | Van Marter Building | Kingman | `a78ff940-61e8-4d38-9f1e-332a4efdec08` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [86001175](86001175/README.md) | Walker, O. E., House | Kingman | `cc500704-93f7-4ee7-98b2-dbf2a7d845a8` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/3/2 = 3.20'}] |
| [86001176](86001176/README.md) | White, Dr. Toler R., House | Kingman | `945c58a2-2e2f-4bfe-9644-f108f9ffb51a` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}] |
| [86001177](86001177/README.md) | Williams, E. B., House | Kingman | `42002ba5-a3ec-4346-9206-3d9e1c995e03` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [86001178](86001178/README.md) | Wright, J. B., House | Kingman | `a30649cb-716d-4cfd-b056-9463698f2d95` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [86001179](86001179/README.md) | Ziemer, Charles, House | Kingman | `d6299b12-3109-4d0a-ad70-6ca3fd9b6563` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [86003763](86003763/README.md) | Blakely, Ross H., House | Kingman | `77de07a0-a4a7-48ae-bea3-62609ecdf51f` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [87001160](87001160/README.md) | Anderson, R. L., House | Kingman | `40453068-145f-4d92-909f-0b5c78edb32e` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2/3 = 2.80'}] |
| [93001324](93001324/README.md) | Black, Arthur F., House | Kingman | `101cea92-ae00-4013-a081-f500dcadc594` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |

## Census refs without a sculpt script yet

- 00001072 Pipe Spring National Monument Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 01000905 Hardyville Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 66000186 Pipe Spring National Monument — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86001113 AT & SF Locomotive — status unmatched, held: structure: tier S, never forced into a building footprint
- 86001153 Kingman Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86001165 Mohave County Hospital — status unmatched, held: no defensible footprint: nearest candidate 321.1m score 21.1
- 88001657 Sand Hollow Wash Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001676 Old Trails Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 99000107 Kingman Army Air Forces Flexible Gunnery School Radio Tower — status unmatched, held: structure: tier S, never forced into a building footprint
