# Rutland County, Vermont — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `vermont-rutland-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 77 · sculpt scripts: 33 · packages built: 33 · package failures: 0 · census refs without sculpt: 44
- Index counts: `{"entries": 77, "finished": 2, "held": 31, "queued": 0, "unmatched": 44, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01001240](01001240/README.md) | Chaffee--Moloney Houses | Rutland | `e4ff5d32-0738-4268-a2c3-1717dde12598` | held | HELD | [{'label': 'Initial', 'scores': 'massing_roof 2 / openings_bays 2 / features 2 / materials_color 2 / footprint_fit 2.5 / mean 2.1 (HELD, stage 3)'}] |
| [07000161](07000161/README.md) | West Haven Baptist Church | West Haven | `274cd51c-051a-437c-882d-592ba6673fcf` | held | HELD | [{'label': 'Initial', 'scores': 'massing_roof 3 / openings_bays 2.5 / features 2.5 / materials_color 2.5 / footprint_fit 3.5 / mean 2.8 (HELD, stage 3)'}] |
| [07000844](07000844/README.md) | Linden Terrace | Rutland | `8d0c40dd-01ba-4ee5-a00a-7eb4f3d45f1a` | held | HELD | [{'label': 'Initial', 'scores': 'massing_roof 2.5 / openings_bays 2.5 / features 2.5 / materials_color 2.5 / footprint_fit 2.5 / mean 2.5 (HELD, stage 3)'}] |
| [09000917](09000917/README.md) | Braintree School | Pawlet | `aecd0089-0b7d-492d-8086-65c2adfcb95e` | held | HELD | [{'label': 'Initial', 'scores': 'massing_roof 3 / openings_bays 2.5 / features 2.5 / materials_color 2 / footprint_fit 3 / mean 2.6 (HELD, stage 3)'}] |
| [10000349](10000349/README.md) | St. Stanislaus Kostka School and Convent House | West Rutland | `6c58d347-d915-4332-a6bc-a8bddc8e3f21` | held | HELD | [{'label': 'Initial', 'scores': 'massing_roof 2.5 / openings_bays 2 / features 2 / materials_color 2 / footprint_fit 3 / mean 2.3 (HELD, stage 3)'}] |
| [100005704](100005704/README.md) | Immaculate Heart of Mary School | Rutland City | `342387a0-94f5-4cb5-9363-6a58ac16cd29` | held | HELD | [{'label': 'Initial', 'scores': 'massing_roof 2 / openings_bays 1.5 / features 1.5 / materials_color 2 / footprint_fit 3 / mean 2.0 (HELD, stage 3)'}] |
| [100006222](100006222/README.md) | Green Mountain Cottage | Mount Holly | `45581937-6ac5-4447-8bcb-538204fa3efb` | held | HELD | [{'label': 'Initial', 'scores': 'massing_roof 3 / openings_bays 2.5 / features 2.5 / materials_color 2.5 / footprint_fit 2.5 / mean 2.6 (HELD, stage 3)'}] |
| [100012621](100012621/README.md) | Justsuitsus | Castleton | `14d8845e-b88c-4a9f-874c-e857b65729d8` | held | HELD | [{'label': 'Initial', 'scores': 'massing_roof 2.5 / openings_bays 2 / features 2.5 / materials_color 2.5 / footprint_fit 2.5 / mean 2.4 (HELD, stage 3)'}] |
| [14000133](14000133/README.md) | Watkins School | Rutland | `d5ed89e7-5e62-4848-8c18-d3de738f517b` | held | HELD | [{'label': 'Initial', 'scores': 'massing_roof 3 / openings_bays 3 / features 2.5 / materials_color 2 / footprint_fit 3.5 / mean 2.8 (HELD, stage 3)'}] |
| [71000058](71000058/README.md) | Castleton Medical College Building | Castleton | `fae17ff3-fb6b-403f-a0bb-e06d72f58d29` | held | HELD | [{'label': 'Initial', 'scores': 'massing_roof 3 / openings_bays 2 / features 2.5 / materials_color 2.5 / footprint_fit 2.5 / mean 2.5 (HELD, stage 3)'}] |
| [76000146](76000146/README.md) | Clarendon House | Clarendon Springs | `1671d2ca-c64d-49fc-b387-8a487a470915` | held | HELD | [{'label': 'Initial', 'scores': 'massing_roof 2.5 / openings_bays 2.5 / features 2.5 / materials_color 2 / footprint_fit 3 / mean 2.5 (HELD, stage 3)'}] |
| [76000147](76000147/README.md) | Longfellow School | Rutland | `ab7a5067-5267-4a43-9d4f-97b1de87efbf` | held | HELD | [{'label': 'Initial', 'scores': 'massing_roof 2 / openings_bays 2 / features 1.5 / materials_color 1.5 / footprint_fit 2.5 / mean 1.9 (HELD, stage 3)'}] |
| [77000100](77000100/README.md) | Poultney Central School | Poultney | `bedb48d8-361a-43ee-ab6e-856878ed5cfb` | held | HELD | [{'label': 'Initial', 'scores': 'massing_roof 2.5 / openings_bays 2.5 / features 2 / materials_color 2 / footprint_fit 2.5 / mean 2.3 (HELD, stage 3)'}] |
| [77000101](77000101/README.md) | Sudbury Congregational Church | Sudbury | `228e18f1-fca1-4647-8cb8-6e47e9e9b44a` | held | HELD | [{'label': 'Initial', 'scores': 'massing_roof 2.5 / openings_bays 2 / features 2 / materials_color 2 / footprint_fit 3 / mean 2.3 (HELD, stage 3)'}] |
| [78000239](78000239/README.md) | Baxter, H. H., Memorial Library | Rutland | `a4a48ecb-6162-47cd-9c68-f470da445dd7` | held | HELD | [{'label': 'Initial', 'scores': 'massing_roof 2 / openings_bays 2 / features 2 / materials_color 2.5 / footprint_fit 2.5 / mean 2.2 (HELD, stage 3)'}] |
| [78000242](78000242/README.md) | Hydeville School | Castleton | `ffa57e7f-7123-4f9c-8401-0f7451202c79` | held | HELD | [{'label': 'Initial', 'scores': 'massing_roof 2.5 / openings_bays 2 / features 2 / materials_color 2.5 / footprint_fit 2.5 / mean 2.3 (HELD, stage 3)'}] |
| [78000243](78000243/README.md) | Palmer, Thomas H., House | Pittsford | `d81c5043-67b4-425d-a1af-4d6c2176505e` | held | HELD | [{'label': 'Initial', 'scores': 'massing_roof 2.5 / openings_bays 3.0 / features 2.5 / materials_color 3.5 / footprint_fit 2.5 / mean 2.8 (HELD, stage 3)'}] |
| [78000244](78000244/README.md) | Sudbury School No. 3 | Sudbury | `ab484f47-a513-4879-ab00-1551945f7bba` | held | HELD | [{'label': 'Initial', 'scores': 'massing_roof 2.5 / openings_bays 2.5 / features 2.0 / materials_color 3.0 / footprint_fit 2.0 / mean 2.4 (HELD, stage 3)'}] |
| [79000226](79000226/README.md) | Crowley Cheese Factory | Healdville | `bb781d58-5abd-4e47-a7a4-5db7c837368b` | held | HELD | [{'label': 'Initial', 'scores': 'massing_roof 2.5 / openings_bays 3.0 / features 3.0 / materials_color 3.5 / footprint_fit 2.5 / mean 2.9 (HELD, stage 3)'}] |
| [80000338](80000338/README.md) | Clementwood | Rutland | `b9bfba20-64fb-4e51-a7af-849055d6ac39` | held | HELD | [{'label': 'Initial', 'scores': 'massing_roof 2.5 / openings_bays 2.5 / features 2.5 / materials_color 3.0 / footprint_fit 2.5 / mean 2.6 (HELD, stage 3)'}] |
| [80000388](80000388/README.md) | St. Peter's Church and Mount St. Joseph Convent Complex | Rutland | `c0caef6a-b843-438a-a97c-f80d569bb5e0` | finished | PASS | [{'label': 'Initial', 'scores': 'massing_roof 3.5 / openings_bays 3.5 / features 3.0 / materials_color 3.0 / footprint_fit 3.5 / mean 3.3 (HELD, stage 3)'}] |
| [82001705](82001705/README.md) | Proctor-Clement House | Rutland | `cb720780-fa2f-4457-bbae-4dbce15cb63a` | held | HELD | [{'label': 'Initial', 'scores': 'massing_roof 2.5 / openings_bays 2.5 / features 3.0 / materials_color 3.5 / footprint_fit 2.0 / mean 2.7 (HELD, stage 3)'}] |
| [83003220](83003220/README.md) | Smith, Simeon, House | West Haven | `585c5d32-1e6d-472c-aeff-8cc44fea0b5e` | held | HELD | [{'label': 'Initial', 'scores': 'massing_roof 3.0 / openings_bays 3.0 / features 2.5 / materials_color 3.5 / footprint_fit 2.5 / mean 2.9 (HELD, stage 3)'}] |
| [83003221](83003221/README.md) | West Rutland Town Hall | West Rutland | `50ab1d98-b3e4-4cfc-b261-916bfc55e30b` | held | HELD | [{'label': 'Initial', 'scores': 'massing_roof 3.0 / openings_bays 3.0 / features 2.5 / materials_color 3.5 / footprint_fit 3.0 / mean 3.0 (HELD, stage 3)'}] |
| [84003471](84003471/README.md) | Clarendon Congregational Church | Clarendon | `627ef721-01c9-4f32-b6f5-ecf5590f390a` | finished | PASS | [{'label': 'Initial', 'scores': 'massing_roof 3.5 / openings_bays 3.0 / features 3.0 / materials_color 3.5 / footprint_fit 3.5 / mean 3.3 (HELD, stage 3)'}] |
| [86003220](86003220/README.md) | Hulett Farm | Wallingford | `1eb7bf30-c808-4e34-bb96-541d57e19fc2` | held | HELD | [{'label': 'Initial', 'scores': 'massing_roof 3.0 / openings_bays 3.0 / features 2.5 / materials_color 3.5 / footprint_fit 2.5 / mean 2.9 (HELD, stage 3)'}] |
| [88001579](88001579/README.md) | Perkins, Arthur, House | Rutland | `9c28c444-ff74-4911-bf6f-0679cbe87f03` | held | HELD | [{'label': 'Initial', 'scores': 'massing_roof 3.0 / openings_bays 3.0 / features 3.0 / materials_color 3.5 / footprint_fit 3.0 / mean 3.1 (HELD, stage 3)'}] |
| [88002069](88002069/README.md) | Allen, Nathan, House | Pawlet | `5ef23775-e27d-4092-82de-09e39bad852f` | held | HELD | [{'label': 'Initial', 'scores': 'massing_roof 2.5 / openings_bays 3.0 / features 2.5 / materials_color 3.5 / footprint_fit 2.0 / mean 2.7 (HELD, stage 3)'}] |
| [93001004](93001004/README.md) | Wells Village School | Wells | `e69093fe-0bfa-4857-9896-5c0a132d741d` | held | HELD | [{'label': 'Initial', 'scores': 'massing_roof 2.5 / openings_bays 2.5 / features 2.5 / materials_color 3.5 / footprint_fit 2.5 / mean 2.7 (HELD, stage 3)'}] |
| [95001449](95001449/README.md) | Pawlet Town Hall | Pawlet | `43ebea03-7206-4bea-98be-1093f2ff22ab` | held | HELD | [{'label': 'Initial', 'scores': 'massing_roof 3.5 / openings_bays 3.0 / features 3.5 / materials_color 3.5 / footprint_fit 3.0 / mean 3.3 (HELD, stage 3)'}] |
| [97000024](97000024/README.md) | Kidder, Asahel, House | Fair Haven | `32107feb-4c9e-4a7f-970f-a702468ad477` | held | HELD | [{'label': 'Initial', 'scores': 'massing_roof 2.0 / openings_bays 2.5 / features 2.5 / materials_color 3.5 / footprint_fit 2.0 / mean 2.5 (HELD, stage 3)'}] |
| [98001429](98001429/README.md) | Laurel Glen Mausoleum--Laurel Hall | Shewsbury | `64fd6675-09b8-4a0e-a014-8e767a9ce589` | held | HELD | [{'label': 'Initial', 'scores': 'massing_roof 3.0 / openings_bays 3.0 / features 3.0 / materials_color 3.0 / footprint_fit 3.0 / mean 3.0 (HELD, stage 3)'}] |
| [99000262](99000262/README.md) | East Clarendon Railroad Station | Clarendon | `8539a58e-ef73-41e2-8621-8ad28a226457` | held | HELD | [{'label': 'Initial', 'scores': 'massing_roof 3.5 / openings_bays 3.0 / features 2.5 / materials_color 3.5 / footprint_fit 3.0 / mean 3.1 (HELD, stage 3)'}] |

## Census refs without a sculpt script yet

- 02000414 Gifford Woods State Park — status unmatched, held: district: 2 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 04000769 Kazon Building — status unmatched, held: tier A building: 40x120ft brick Kazon Building; no candidate within 272m in Overture extract (point/footprint mismatch), not forced
- 06000139 Fort Vengeance Monument Site — status unmatched, held: site: tier S, no building footprint assigned
- 07000845 Scoville, Anthony, House — status unmatched, held: tier A building: Scoville House; nearest candidate 146m, no defensible footprint, not forced
- 07001170 Kingsley Grist Mill Historic District — status unmatched, held: district: 4 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 09000892 Bridge 4 — status unmatched, held: structure: tier S, never forced into a building footprint
- 14000923 Brown Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 74000250 Brown Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 74000251 Cooley Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 74000252 Dean Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 74000253 Depot Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 74000254 Forestdale Iron Furnace — status unmatched, held: site: tier S, no building footprint assigned
- 74000255 Gorham Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 74000256 Hammond Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 74000257 Kingsley Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 74000258 Sanderson Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 76000145 Brandon Village Historic District — status unmatched, held: district: 245 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 76000148 Rutland Courthouse Historic District — status unmatched, held: district: 87 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 78000240 Benson Village — status unmatched, held: district: 77 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 78000241 East Poultney Historic District — status unmatched, held: district: 54 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 79000225 Castleton Village Historic District — status unmatched, held: district: 87 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 80000339 Fair Haven Green Historic District — status unmatched, held: district: 42 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 80000340 Hyde's Hotel — status unmatched, held: tier B complex: Hyde's Hotel/Hyde Manor resort complex (18 contributing); polygon candidates ambiguous, main 80x180ft block not identifiable, not forced
- 80000387 Rutland Downtown Historic District — status unmatched, held: district: 90 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 80000425 Tinmouth Historic District — status unmatched, held: district: 14 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 82001704 Pittsford Green Historic District — status unmatched, held: district in building clothing: Pittsford Green Historic District, 23 contributing buildings; point-in candidate is one contributing building, no single footprint assigned
- 83003219 Danby Village Historic District — status unmatched, held: district: 71 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 84000424 Wallingford Main Street Historic District — status unmatched, held: district: 116 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 85003239 Middletown Springs Historic District — status unmatched, held: district: 126 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 86003212 Rural Otter Creek Valley Historic District — status unmatched, held: district: 33 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 86003215 Waldo, Homer, Farm — status unmatched, held: tier B farm: Waldo Farm, 5 contributing; nearest 34m candidate not defensible as main house, not forced
- 86003221 Hall, Gen. Robinson, House — status unmatched, held: tier B building: Hall House 2.5-story brick main block; nearest footprint 108m2/4.9m high is a fragment/ell, not defensible, not forced
- 86003224 Hager Farm — status unmatched, held: tier B farm: Hager Farm, 5 contributing; nearest 37m, no defensible main-house footprint, not forced
- 86003228 Fox--Cook Farm — status unmatched, held: tier B farm: Fox-Cook Farm, 7 contributing; nearest 32m, no defensible main-house footprint, not forced
- 88000649 Poultney Main Street Historic District — status unmatched, held: district: 94 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 89001817 Mountain View Stock Farm — status unmatched, held: district: 10 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 90000338 Marble Street Historic District — status unmatched, held: district: 18 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 90001493 Colburn Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 91001608 Cold River Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 91001609 Marble Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 91001675 Smith, Simeon, Mansion — status unmatched, held: district: 2 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 92001479 Mission of the Church of Our Savior — status unmatched, held: district: 6 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 95000572 Hosford--Sherman Farm — status unmatched, held: district: 3 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 99001346 Brandon State School — status unmatched, held: district: 7 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
