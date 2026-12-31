# Addison County, Vermont — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `vermont-addison-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 75 · sculpt scripts: 50 · packages built: 50 · package failures: 0 · census refs without sculpt: 25
- Index counts: `{"entries": 75, "finished": 4, "held": 46, "queued": 0, "unmatched": 25, "publishableRefs": 4}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000829](00000829/README.md) | Union Church | New Haven | `6f424378-bd74-44cb-aac5-facf880f7d63` | held | HELD | 3.4 |
| [01000210](01000210/README.md) | First Congregational Church | Orwell | `1493e2f9-ef3b-4350-bb10-954cd61ff180` | held | HELD | 3.3 |
| [01000212](01000212/README.md) | Salisbury Congregational Church | Salisbury | `eaaf1d14-787b-4644-8f6f-86dbd1b45192` | held | HELD | 3.4 |
| [01000733](01000733/README.md) | Daniels, Capts. Louis and Philomene, House | Vergennes | `3c5909cd-0c89-469a-b17d-49e857924572` | held | HELD | 2.8 |
| [01001363](01001363/README.md) | Lampson School | New Haven | `b7d9f011-d692-47a5-9007-6551d0fc431f` | held | HELD | 3.4 |
| [02000776](02000776/README.md) | Glen Dale | Cornwall | `17d03bb0-6ecf-4904-a8b5-151e8504e0bc` | held | HELD | 3.2 |
| [02001380](02001380/README.md) | Brooksville Advent Church | New Haven | `bd9f7541-0494-4257-b7dd-6ceb4f494ce6` | finished | PASS | 3.5 |
| [05000804](05000804/README.md) | Cornwall General Store | Cornwall | `50762040-033d-4c16-8287-be6288e47cd8` | held | HELD | 3.0 |
| [05001423](05001423/README.md) | House at 215 School Street | Shoreham | `fb8fffb3-7e72-44a0-85ab-7801944cf7e2` | held | HELD | 3.0 |
| [08000157](08000157/README.md) | Bottum Farm | New Haven | `2de08f99-17bf-4c9e-9658-b5cc6cbebc5c` | held | HELD | 3.2 |
| [100005912](100005912/README.md) | Salisbury Village Blacksmith Shop | Salisbury | `c0d4f175-e0aa-480c-b940-9891e0f04757` | held | HELD | 3.0 |
| [100006640](100006640/README.md) | Vergennes Station House | Ferrisburgh | `8212a157-3c1f-44e7-aa46-13e5ffa2242c` | held | HELD | 2.9 |
| [100007574](100007574/README.md) | Addison Town Hall | Addison | `8534a6c1-913f-4a3b-a8c9-fc4b529f0f73` | held | HELD | 3.1 |
| [100008689](100008689/README.md) | East Monkton Church | Monkton | `7e9e3ffd-6ae2-4aac-a788-f9fec959f0c1` | held | HELD | 3.4 |
| [15000376](15000376/README.md) | First Congregational Church of Cornwall Parsonage | Cornwall | `33f33392-249c-4030-854f-7132cedca56b` | held | HELD | 2.9 |
| [16000791](16000791/README.md) | Stone, Ruth, House | Goshen | `87551bd0-d6e1-4f65-83ab-5cefa6e82655` | held | HELD | 3.0 |
| [66000798](66000798/README.md) | Willard, Emma, House | Middlebury | `5566b928-ba90-418f-9ec2-c492bd05318d` | held | HELD | 2.7 |
| [71000073](71000073/README.md) | Chimney Point Tavern | Addison | `3f657331-0094-4dc5-b7a5-84830632f42a` | held | HELD | 2.9 |
| [73000180](73000180/README.md) | Ripton Community House | Ripton | `332220bb-575f-4ba7-8318-a8ce351d85d7` | held | HELD | 3.0 |
| [73000181](73000181/README.md) | Stone Mill | Middlebury | `93a45573-24b8-4c52-984a-574040ff7954` | held | HELD | 2.9 |
| [73000182](73000182/README.md) | Strong, Gen. Samuel, House | Vergennes | `2303f03a-fcdc-44c9-885d-d0415debe5d3` | held | HELD | 3.1 |
| [74000201](74000201/README.md) | Rokeby | Ferrisburg | `fc24a634-8c45-4c6c-8f35-61f166644e53` | held | HELD | 2.9 |
| [74000202](74000202/README.md) | Wilcox-Cutts House | Orwell | `dd963446-e62b-47bd-bb03-5e942f635846` | held | HELD | 2.9 |
| [75000136](75000136/README.md) | Old Stone Blacksmith Shop | Cornwall | `6f510b26-90b9-4cb1-bb59-098419dc5e55` | held | HELD | 3.3 |
| [77000093](77000093/README.md) | District Six Schoolhouse | Shoreham | `f5df9b57-9ef2-433d-a8e6-6746f795e850` | held | HELD | 2.9 |
| [78000224](78000224/README.md) | Hawley's Ferry House | Ferrisburg | `6264ec8f-f264-4746-93d0-5ccd0e5e4dda` | held | HELD | 2.9 |
| [78000225](78000225/README.md) | Monkton Town Hall | Monkton | `5e7e5bd0-778f-4fe4-bfef-8eb20a902d28` | held | HELD | 3.2 |
| [78000226](78000226/README.md) | New Haven Junction Depot | New Haven | `a5d00fb3-82c6-4cf1-8a59-f495f7e71d85` | held | HELD | 3.4 |
| [78000227](78000227/README.md) | Union Meetinghouse | Ferrisburg | `9174f4fd-8191-4941-b699-49b1e00d884f` | held | HELD | 3.0 |
| [78003202](78003202/README.md) | Addison Baptist Church | Addison | `591e65d6-235f-4ab2-b870-a626ac8e3e5b` | held | HELD | 3.1 |
| [79000216](79000216/README.md) | Strong, Samuel Paddock, House | Vergennes | `d3390fbb-bea4-43b3-847e-27a4bbbc9d72` | held | HELD | 2.9 |
| [80000323](80000323/README.md) | District School No. 1 | Panton | `802cba74-db9a-44ae-bdd6-eeb532fdb1a8` | held | HELD | 3.0 |
| [80000324](80000324/README.md) | Hand's Cove | Shoreham | `cbfb0988-8227-4a98-b1e1-f2d5e79981ae` | held | HELD | 2.9 |
| [80000325](80000325/README.md) | Hoag Gristmill and Knight House Complex | Starksboro | `0b5efe28-3142-4ace-b9ff-b291855a6307` | held | HELD | 2.9 |
| [80000326](80000326/README.md) | Strong, John, House | Addison | `9295d639-34de-4067-bcc7-0bc91814901b` | held | HELD | 3.3 |
| [80000423](80000423/README.md) | Larrabee's Point Complex | Shoreham | `7761fb31-be18-4ec4-8a11-51b5bceb2613` | held | HELD | 3.2 |
| [83003204](83003204/README.md) | Waybury Inn | East Middlebury | `ed756c34-18e7-48ef-9651-e4db6944610d` | held | HELD | 2.9 |
| [84000674](84000674/README.md) | Stagecoach Inn | Leicester | `f5559488-c816-444c-adea-27791afc96a2` | held | HELD | 3.0 |
| [85002768](85002768/README.md) | Starksboro Village Meeting House | Starksboro Village | `bece34d9-f73a-4e4d-a21c-f9d583a59625` | finished | HELD | 3.6 |
| [85002769](85002769/README.md) | South Starksboro Friends Meeting House and Cemetery | Starksboro | `0b4972e7-c5c7-4ff6-acb2-9adf8900a974` | finished | HELD | 3.5 |
| [86001035](86001035/README.md) | Cornwall Town Hall | Cornwall | `a84646ba-ba5d-42da-9693-651b1cf85320` | held | HELD | 3.0 |
| [88001043](88001043/README.md) | Leicester Meeting House | Leicester | `2845096d-837c-42ac-b5fc-85a2b10b0063` | held | HELD | 3.2 |
| [88001045](88001045/README.md) | School House and Town Hall | Leicester | `85aadc12-54d6-4e1e-898c-363aea831892` | held | HELD | 3.4 |
| [88003121](88003121/README.md) | Monkton Borough Baptist Church | Monkton | `f362528f-7cf9-46f8-a195-ad8587d49a71` | held | HELD | 3.2 |
| [95001262](95001262/README.md) | Salisbury Town Hall | Salisbury | `05143b3d-d5c1-43ff-a5af-cae42c818973` | held | HELD | 3.2 |
| [96000387](96000387/README.md) | Wesleyan Methodist Church | Weybridge | `f622cdd6-d197-4279-ab0e-b4055ed0fc01` | held | HELD | 3.4 |
| [96000388](96000388/README.md) | Cotton Free Library | Weybridge | `76b9aab3-9bcb-4fb1-a0b5-79bced7a668a` | finished | PASS | 3.5 |
| [96001519](96001519/README.md) | Chipman's Point | Orwell | `dda7dfa8-808a-40fc-88c8-3c51ea028190` | held | HELD | 2.9 |
| [97001162](97001162/README.md) | Stone Row, Old | Middlebury | `e6562974-c443-4d86-a971-c0f341413c7c` | held | HELD | 3.0 |
| [99000218](99000218/README.md) | Fletcher, Paris and Anna, House | Bridport | `dd6a43bf-1aff-41ab-8747-08465f5b91d7` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 01000211 Shoreham Congregational Church — status unmatched, held: building unmatched: Shoreham Congregational Church at 28 School St; NRHP point ~400m from village cluster and no stored candidate; several unnamed Overture footprints near School/Main but none identified defensibly, not forced
- 02001381 Dog Team Tavern — status unmatched, held: building unmatched: Dog Team Tavern burned 2006-09-01, demolished and removed from NRHP 2016-03-22; still in supplied NPS GIS census, no extant building to sculpt
- 03000395 Vergennes Residential Historic District — status unmatched, held: district: Vergennes Residential Historic District, 97 contributing buildings; district-contributing models later, not forced into one footprint
- 06000488 Bridge 26 — status unmatched, held: structure: tier S, Bridge 26; never forced into a building footprint
- 100003222 Camp Marbury Historic District — status unmatched, held: district: Camp Marbury Historic District, 9 contributing buildings; district-contributing models later, not forced into one footprint
- 68000046 Frost, Robert, Farm — status unmatched, held: building unmatched: Robert Frost Farm; no stored candidate and no Overture buildings within 500m of NPS point or published coordinates in extract, no defensible footprint
- 71000079 Mount Independence — status unmatched, held: site: Mount Independence; no building footprint assigned
- 73000183 University of Vermont Morgan Horse Farm — status unmatched, held: district: University of Vermont Morgan Horse Farm, 3 contributing buildings; district-contributing models later, not forced into one footprint
- 74000198 East Shoreham Covered Railroad Bridge — status unmatched, held: structure: tier S, East Shoreham Covered Railroad Bridge; never forced into a building footprint
- 74000199 Halpin Covered Bridge — status unmatched, held: structure: tier S, Halpin Covered Bridge; never forced into a building footprint
- 74000200 Pulp Mill Covered Bridge — status unmatched, held: structure: tier S, Pulp Mill Covered Bridge; never forced into a building footprint
- 74000386 Cedar Swamp Covered Bridge — status unmatched, held: structure: tier S, Cedar Swamp Covered Bridge; never forced into a building footprint
- 76000136 Vergennes Historic District — status unmatched, held: district: Vergennes Historic District, 72 contributing buildings; district-contributing models later, not forced into one footprint
- 76000223 Middlebury Village Historic District — status unmatched, held: district: Middlebury Village Historic District, 385 contributing buildings; district-contributing models later, not forced into one footprint
- 80000422 Middlebury Village Historic District (Boundary Increase) — status unmatched, held: district: Middlebury Village Historic District (Boundary Increase), 72 contributing buildings; district-contributing models later, not forced into one footprint
- 83003203 Bristol Downtown Historic District — status unmatched, held: district: Bristol Downtown Historic District, 19 contributing buildings; district-contributing models later, not forced into one footprint
- 88003082 Heights, The — status unmatched, held: district: Heights, The, 5 contributing buildings; district-contributing models later, not forced into one footprint
- 89001789 Shard Villa — status unmatched, held: district: Shard Villa, 6 contributing buildings; district-contributing models later, not forced into one footprint
- 91001604 Middlebury Gorge Concrete Arch Bridge — status unmatched, held: structure: tier S, Middlebury Gorge Concrete Arch Bridge; never forced into a building footprint
- 93000241 Witherell Farm — status unmatched, held: district: Witherell Farm, 4 contributing buildings; district-contributing models later, not forced into one footprint
- 93000531 Hamilton, John, Farmstead — status unmatched, held: district: Hamilton, John, Farmstead, 10 contributing buildings; district-contributing models later, not forced into one footprint
- 94000176 Salisbury Fish Hatchery — status unmatched, held: district: Salisbury Fish Hatchery, 2 contributing buildings; district-contributing models later, not forced into one footprint
- 94001518 Fenn Farm — status unmatched, held: district: Fenn Farm, 7 contributing buildings; district-contributing models later, not forced into one footprint
- 94001523 Doolittle, Colonel Ephraim and Sarah, Farm — status unmatched, held: district: Doolittle, Colonel Ephraim and Sarah, Farm, 8 contributing buildings; district-contributing models later, not forced into one footprint
- 95000214 Field Farm — status unmatched, held: district: Field Farm, 8 contributing buildings; district-contributing models later, not forced into one footprint
