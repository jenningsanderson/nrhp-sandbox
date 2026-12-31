# Cache County, Utah — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `utah-cache-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 80 · sculpt scripts: 71 · packages built: 71 · package failures: 0 · census refs without sculpt: 9
- Index counts: `{"entries": 80, "finished": 25, "held": 46, "queued": 0, "unmatched": 9, "publishableRefs": 25}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00001066](00001066/README.md) | Whittier School | Logan | `af12ae97-d370-4771-a9be-4c745868efde` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/2/3/3 = 2.80'}] |
| [02000508](02000508/README.md) | Richmond Interurban Depot | Richmond | `659f0e06-be9c-4fe8-bcf3-8d9255991d6f` | held | HELD | [{'label': 'Final', 'scores': '2/3/2/3/2 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2 = 2.80'}] |
| [03000736](03000736/README.md) | Elite Hall | Hyrum | `fde2f26a-ccd3-44d8-9e1d-d87586fea693` | held | HELD | [{'label': 'Final', 'scores': '4/3/2/3/4 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/3/3/3/4 = 3.40'}] |
| [04001118](04001118/README.md) | Bell--Johnson House | Richmond | `772f51f2-48b2-4014-842b-bfc9db88472a` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/3/2/3/3 = 2.80'}] |
| [04001120](04001120/README.md) | Burnham, James and Amy, Farmstead | Richmond | `e3c815de-d3a7-4750-b7c0-5a7e477739f8` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/3 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [04001121](04001121/README.md) | Christensen, Carl F. and Sophia, House | Richmond | `d2f98697-4007-41db-ad79-4c2672ac64b3` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/3 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [04001122](04001122/README.md) | Hendricks Confectionery Building | Richmond | `33137aee-77a7-4a48-b923-3ef2cac0c9b1` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/2 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2 = 2.80'}] |
| [04001123](04001123/README.md) | Hendricks, Layfayette and Elizabeth W., HOuse | Richmond | `ebfafec1-b7bd-4520-8f25-b360213d5260` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/4 = 3.60'}] |
| [04001124](04001124/README.md) | Hendricks, William S. and Margaret R., House | Richmond | `ef039a85-6796-48e6-9911-5911727191d2` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/3/3/4/4 = 3.60'}] |
| [04001125](04001125/README.md) | Hobson--Hill House | Richmond | `715f4288-fed6-49eb-a799-1ecc3d3aedad` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/4 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/4 = 3.20'}] |
| [04001126](04001126/README.md) | Knapp, Morgan A. and Clarissa R., House | Richmond | `ffda9d71-9ee6-4ea7-8f06-ea6b125ab415` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/4/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/3/4/4/3 = 3.60'}] |
| [04001127](04001127/README.md) | Merrill, Louis Edgar and Clara H., House | Richmond | `862640b1-d7bd-4c62-b5ec-454a680017fb` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/4 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/4/4 = 3.40'}] |
| [04001128](04001128/README.md) | Morrison, Hattie Merrill, Farmstead | Richmond | `e5a97fd4-3721-4996-a70a-58cf1d8afebf` | held | HELD | [{'label': 'Final', 'scores': '2/3/2/3/3 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [04001131](04001131/README.md) | Webb, S. Milton and Alba C., House | Richmond | `30cda6ee-4b84-4642-85c0-70178a279544` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [05001038](05001038/README.md) | Sigma Chi Fraternity House | Logan | `17c45b06-51d8-4693-8949-93e97cc2cd69` | held | HELD | [{'label': 'Final', 'scores': '2/2/2/4/3 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/3/3/4/3 = 3.20'}] |
| [05001106](05001106/README.md) | McMurdie--White Farmstead | Paradise | `00687788-9c0d-4776-98be-c53b1174c785` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/3/2 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2 = 2.80'}] |
| [06001192](06001192/README.md) | Hatch's Camp | Cache National Forest | `88703c24-cc32-4ff4-b089-001e79a85dfc` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/2/2 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2 = 2.80'}] |
| [08000057](08000057/README.md) | Barrett, William & Elizabeth, Farmstead | Mendon | `64c31682-6289-4897-997a-88d7d9fa4a18` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [08000058](08000058/README.md) | Forster Hotel | Mendon | `d0c470f1-6602-40e1-aaae-2b8a863c47fb` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/4/4 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/3/3/4/4 = 3.40'}] |
| [08000059](08000059/README.md) | Mendon Station | Mendon | `653c78c2-5760-4ad7-bfa2-9a957cc8a85e` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/4/3 = 3.60'}] |
| [08000060](08000060/README.md) | Muir House | Mendon | `0fc75852-4ca7-47e4-acbf-123039ce3da2` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/3/2 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2 = 2.80'}] |
| [08000061](08000061/README.md) | Whitney, James F. & Mary Jane, House | Mendon | `7f75bf1f-c246-4ee3-b8fc-14e00c5bd84b` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/3/3/3/3 = 3.20'}] |
| [09000017](09000017/README.md) | Crockett House | Logan | `75d137f0-0da3-4b48-9d86-bd671e931b79` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/3/3/3/4 = 3.40'}] |
| [100000509](100000509/README.md) | Smithfield Tabernacle--Youth Center | Smithfield | `b4e56932-4111-49e1-b9ba-6206604c1241` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/4/4 = 3.80'}] |
| [100001077](100001077/README.md) | River Heights Sinclair Station | River Heights | `3c31cce3-a901-4ea8-97b1-1d72c9822b01` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/4/3 = 3.20'}] |
| [100006917](100006917/README.md) | Watterson, William, Jr., and Caroline, House | Logan | `e612b3df-9a8e-4da7-8c31-f37860087ad4` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/3/3/4/3 = 3.40'}] |
| [100006935](100006935/README.md) | Borden Company Plant | Logan | `74f6daa6-5034-4545-acdb-48b1e77b6ce0` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/3/2/3/4 = 3.00'}] |
| [72001258](72001258/README.md) | Old Main, Utah State University | Logan | `da3d8920-39bc-4a4d-b6f1-05fcaf40875f` | held | HELD | [{'label': 'Final', 'scores': '2/3/1/4/4 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/4/4 = 3.40'}] |
| [75001800](75001800/README.md) | Logan Tabernacle | Logan | `b96f8474-c8b8-48fd-aa1a-43b553d1b26e` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/3/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/3/4/3/4 = 3.60'}] |
| [75001801](75001801/README.md) | Logan Temple | Logan | `913f1872-7c77-4ee3-9206-751fed09b571` | held | HELD | [{'label': 'Final', 'scores': '4/3/2/3/5 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/3/3/3/4 = 3.40'}] |
| [76001811](76001811/README.md) | Eccles, David, House | Logan | `d7877af2-20e5-4185-8879-125af639f847` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/3 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [79002489](79002489/README.md) | Logan LDS Sixth Ward Church | Logan | `81cd8e20-cb97-4a8e-8b14-bf1045488660` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/4/2 = 3.00'}] |
| [79002490](79002490/README.md) | Howell-Theurer House | Wellsville | `5285833d-8337-46ea-8b65-938146621b01` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
| [80003891](80003891/README.md) | Hyrum First Ward Meetinghouse | Hyrum | `f9f9b318-3df5-4c94-8a48-ac9be1da4209` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/4 = 3.80'}] |
| [80003893](80003893/README.md) | Wellsville Tabernacle | Wellsville | `0a0959dc-0aee-46d1-9153-32840f4bbe59` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/3/3/4/4 = 3.60'}] |
| [81000580](81000580/README.md) | Smithfield Public Library | Smithfield | `d61197d5-0639-4583-b389-99d9ebf35c2a` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/4 = 3.60'}] |
| [82004108](82004108/README.md) | Lee, John E., House | Hyde Park | `3d9f604f-92d7-4cd2-851b-3f2d255f9eb4` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4/2 = 3.30'}] |
| [82004109](82004109/README.md) | Hanson, Soren, House | Hyrum | `9845b4fd-7e4d-404c-9b32-b1fb0dfe91b7` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/3.5/4/3 = 3.70'}] |
| [82004110](82004110/README.md) | Smith, William McNeil, House | Logan | `71dd4ab3-c38c-4926-8730-e5784a29ed55` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/4 = 3.60'}] |
| [82004111](82004111/README.md) | Gardner, James, House | Mendon | `f23d296a-7407-4cd2-9e90-496feb18dda6` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
| [82004112](82004112/README.md) | Providence LDS Chapel and Meetinghouse | Providence | `fe1ac5a4-851d-45c7-9dce-d03787e77449` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/4/2 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/4/3.5/4/2 = 3.40'}] |
| [82004113](82004113/README.md) | Douglas General Mercantile | Smithfield | `aae001ca-d8cf-40f1-a413-4b0a314661be` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '3.5/4/3.5/3/3 = 3.40'}] |
| [82004114](82004114/README.md) | Riggs, Zial, House | Wellsville | `fc538652-a2fb-4e23-954f-e68b5956ba80` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/4/2 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/3.5/3/4/2 = 3.10'}] |
| [82004846](82004846/README.md) | Bradshaw, George, House and Joshua Salisbury/George Bradshaw Barn | Wellsville | `f015f95e-f9f2-4af4-9b76-9e138f308e4f` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/4 = 3.60'}] |
| [82004847](82004847/README.md) | Mitton, Samuel Crowthers, House | Wellsville | `bfce963f-ded4-48e7-b197-97b34c5b721d` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
| [83004416](83004416/README.md) | Baker, George Washington, House | Mendon | `59687e63-0d12-4007-a305-10bfe623d6c1` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4/3 = 3.50'}] |
| [83004417](83004417/README.md) | Baker, Samuel, House | Mendon | `9006e526-1ef1-4cf1-b073-dbcc7dd8f873` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4/2 = 3.30'}] |
| [83004418](83004418/README.md) | Willie, James G., House | Mendon | `e37bd3b8-09e9-45f4-a8a6-eef7a1a7f3dc` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/3/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/3.5/3.5/3.5/3 = 3.50'}] |
| [84000147](84000147/README.md) | Richmond Carnegie Library | Richmond | `6998eded-6ca5-4dbc-9575-b0afbaea6eec` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/4 = 3.60'}] |
| [85000250](85000250/README.md) | Clarkston Tithing Granary | Clarkston | `e4ddaf14-490e-4d0b-9ab1-dc4ef9d7d60f` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/3/3 = 2.80'}, {'label': 'Re-Judge', 'scores': '3.5/3/3/3/3 = 3.10'}] |
| [85000251](85000251/README.md) | Hyrum Stake Tithing Office | Hyrum | `c38c7e53-7891-458d-85ed-ef1fdaff5b6d` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4/2 = 3.30'}] |
| [85000252](85000252/README.md) | Lewiston Tithing Office and Granary | Lewiston | `304da774-9c12-4564-bce9-5dc68020e150` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '3.5/3/3/4/2 = 3.10'}] |
| [85000253](85000253/README.md) | Paradise Tithing Office | Paradise | `6be3b89b-d1db-4e4a-959d-b4bee0b70c75` | held | HELD | [{'label': 'Final', 'scores': '2/3/2/4/2 = 2.60'}, {'label': 'Re-Judge', 'scores': '2.5/3.5/2.5/4/2 = 2.90'}] |
| [85000256](85000256/README.md) | Richmond Tithing Office | Richmond | `0faff25f-103a-4c38-bc7b-b94aa2bb912b` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/4 = 4.00'}] |
| [85000258](85000258/README.md) | Smithfield Tithing Office | Smithfield | `6ff5cdb4-56b4-436f-8617-3f918fa88552` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4/2 = 3.30'}] |
| [85000799](85000799/README.md) | Lewiston Community Building | Lewiston | `5195fc9f-73bd-4b8d-bc2f-51b0f9c79a52` | finished | PASS | [{'label': 'Final', 'scores': '4/3/2/4/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/3/3/4/4 = 3.60'}] |
| [85000800](85000800/README.md) | Home Economics/Commons Building | Logan | `1bcf6344-4adb-47d9-9a6f-37b5ddffc16a` | finished | PASS | [{'label': 'Final', 'scores': '4/3/2/3/4 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/3.5/3.5/3.5/4 = 3.70'}] |
| [85000801](85000801/README.md) | Logan Fish Hatchery Caretaker's Residence | Logan | `02ff3557-15a4-4b2f-817d-0fe0b35bc892` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/4/2 = 2.80'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4/2 = 3.30'}] |
| [85000802](85000802/README.md) | Logan Municipal Slaughterhouse | Logan | `d1a1691c-e908-4b04-ad25-6c84ab5d6fde` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3/2 = 3.00'}] |
| [85001844](85001844/README.md) | Logan High School Gymnasium | Logan | `2695c9da-d23b-42c8-99e2-f87e8cd610c1` | held | HELD | [{'label': 'Final', 'scores': '2/2/2/3/1 = 2.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/3.5/2 = 2.90'}] |
| [85003199](85003199/README.md) | Logan Temple Barn | Logan | `b25990b8-49cd-4ebe-a01c-0346e70d1283` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/2 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/3.5 = 3.90'}] |
| [86000731](86000731/README.md) | Richmond Community Building | Richmond | `8dfd7c6d-3325-49ca-bc27-6e5b83a02672` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4/4 = 3.70'}] |
| [86000735](86000735/README.md) | Women's Residence Hall | Logan | `e0dcb19f-8ddb-4740-a804-75a45a582bec` | held | HELD | [{'label': 'Final', 'scores': '2/1/2/3/1 = 1.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/3.5/2 = 2.90'}] |
| [88003439](88003439/README.md) | Wellsville Relief Society Meeting House | Wellsville | `28fb245d-a856-4c97-bfdc-2fab2d27e19b` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/3/2 = 2.60'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2 = 3.20'}] |
| [92000892](92000892/README.md) | Zollinger, Ferdinand, Jr., House | Providence | `7d6fc4f1-faf1-45ab-bb6b-01c83b8841c3` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/4/2 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/3.5/4/4/2 = 3.50'}] |
| [93001576](93001576/README.md) | Ewing, Samuel and Lana, House | Smithfield | `05f45a4f-497b-40a9-ac35-3921224b47e5` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/4/2 = 2.80'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/4/4/2 = 3.40'}] |
| [93001578](93001578/README.md) | James, John P. and Sarah, House | Paradise | `9e28d888-af21-40c6-afac-8f3e06b26a24` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '3.5/4/3.5/4/3 = 3.60'}] |
| [96000589](96000589/README.md) | Richmond Relief Society Hall | Richmond | `906a07dc-afc4-40ce-8c1a-6fdb07671dd2` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '3.5/4/3.5/4/2 = 3.40'}] |
| [97000225](97000225/README.md) | Olson, Erick Lehi and Ingrid Larsen, House | River Heights | `b85634b5-875b-450c-beb9-a5fcf3b39fcd` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4/3 = 3.50'}] |
| [97000261](97000261/README.md) | Bankhead, Heber K. and Rachel H., House | Wellsville | `7d07a832-134d-47d1-83fd-7dc78582112c` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/3.5/4/4/3 = 3.70'}] |
| [97001308](97001308/README.md) | Pond, Martin and Martha, Farmstead | Lewiston | `11309c52-f95a-44d9-884f-10fa94e13b28` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/4/2 = 2.60'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4/2 = 3.30'}] |

## Census refs without a sculpt script yet

- 04001129 Plant Auto Company Building — status unmatched, held: Demolished; removed from NRHP 2018-03-26 (removal form: property has been demolished). No extant footprint to model; candidates are replacement commercial buildings.
- 04001130 Richmond City Grandstand & Baseball Field — status unmatched, held: structure: tier S, never forced into a building footprint
- 07001169 Providence Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 73001860 Newton Reservoir — status unmatched, held: site: tier S, never forced into a building footprint
- 79002488 Logan Center Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80003890 Harris, Martin, Gravesite — status unmatched, held: site: tier S, never forced into a building footprint
- 85000798 Benson Elementary School — status unmatched, held: Demolished between 1993 and 2002, removed from NRHP 2025-12-29 (secondary); nearest footprint is LDS church 1922 m2 at 34.9 m, rejected. No defensible footprint.
- 85003386 Holley--Globe Grain and Milling Company Elevator — status unmatched, held: structure: tier S, never forced into a building footprint
- 92000338 Tony Grove Ranger Station Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
