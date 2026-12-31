# Windham County, Vermont — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `vermont-windham-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 101 · sculpt scripts: 35 · packages built: 35 · package failures: 0 · census refs without sculpt: 66
- Index counts: `{"entries": 101, "finished": 2, "held": 33, "queued": 0, "unmatched": 66, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02001344](02001344/README.md) | First Congregational Church and Meetinghouse | Townshend | `c48b3425-a728-4896-871c-391a8e53d057` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 2.5, openings/bays 2.5, features 2, materials/color 3.5, footprint fit 3 (mean 2.7)'}] |
| [04000771](04000771/README.md) | Sabin--Wheat Farm | Putney | `8aa9c9d1-140a-4dee-854a-5559131352b2` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 1.5, openings/bays 2, features 2, materials/color 3, footprint fit 1.5 (mean 2.0)'}] |
| [05000420](05000420/README.md) | Wyatt, Arthur D. and Emma J., House | Brattleboro | `b29c1769-865c-4697-93b6-4852615ff6fc` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3, openings/bays 2.5, features 2.5, materials/color 2.5, footprint fit 2.5 (mean 2.6)'}] |
| [05000806](05000806/README.md) | Butterfield House | Grafton | `17e3915c-947d-46c1-bf78-4f890e8762da` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 2.5, openings/bays 2.5, features 2.5, materials/color 3, footprint fit 2 (mean 2.5)'}] |
| [06001232](06001232/README.md) | Estey Organ Company Factory (Boundary Increase) | Brattleboro | `1d1ae214-23ce-48b6-828b-cc5d17e00136` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 2, openings/bays 3, features 1.5, materials/color 3, footprint fit 2 (mean 2.3)'}] |
| [100006892](100006892/README.md) | Brookline Baptist Church | Brookline | `01fa961e-3241-42b6-9ca4-291ca5575498` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 2.5, openings/bays 2.5, features 2, materials/color 3, footprint fit 3 (mean 2.6)'}] |
| [100007573](100007573/README.md) | Governor Hunt House | Vernon | `d2667cd1-0e29-467b-9c98-42977be1bbf8` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 1.5, openings/bays 2, features 1.5, materials/color 3, footprint fit 2 (mean 2.0)'}] |
| [100008221](100008221/README.md) | Broad Brook Grange Hall | Guilford | `d76cf225-b6d5-4a1b-82f2-676a706aa2f2` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3, openings/bays 2.5, features 2, materials/color 3, footprint fit 3.5 (mean 2.8)'}] |
| [11000517](11000517/README.md) | Broad Brook House | Guilford | `c9216eed-c3bd-47d8-9a64-56757b7bb85b` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 2.5, openings/bays 2.5, features 2, materials/color 3.5, footprint fit 2.5 (mean 2.6)'}] |
| [74000268](74000268/README.md) | Union Station | Brattleboro | `a7033e36-79e6-4ace-bcf9-7045249c5604` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 2, openings/bays 2, features 1.5, materials/color 3, footprint fit 1.5 (mean 2.0)'}] |
| [77000103](77000103/README.md) | Canal Street Schoolhouse | Brattleboro | `5732433a-3c1c-4aee-a441-9ab14b7eebbf` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 2.5, openings/bays 2.5, features 2, materials/color 3, footprint fit 2 (mean 2.4)'}] |
| [77000104](77000104/README.md) | Round Schoolhouse | Brookline | `0df6d284-c058-44fb-aef6-95fb298a0340` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3, openings/bays 2.5, features 1.5, materials/color 3, footprint fit 2 (mean 2.4)'}] |
| [78000250](78000250/README.md) | Harris, William, House | Brattleboro | `1c7db2c7-c1a4-43b6-b9c8-fa17a0b066c1` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3, openings/bays 2.5, features 2.5, materials/color 3.5, footprint fit 2.5 (mean 2.8)'}] |
| [79000230](79000230/README.md) | Grafton Congregational Church and Chapel | Grafton | `55a5b0b5-a90f-44f3-bda7-a4295473a15f` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 2.5, openings/bays 2.5, features 2, materials/color 3, footprint fit 2.5 (mean 2.5)'}] |
| [79000231](79000231/README.md) | Naulakha | Dummerston | `6c748b55-ce0b-44d3-beae-b417841842d6` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3, openings/bays 2.5, features 2.5, materials/color 2.5, footprint fit 3.5 (mean 2.8)'}] |
| [79000232](79000232/README.md) | Rockingham Meetinghouse | Rockingham | `32897b51-4a3d-4cf4-a6a2-1f209763169d` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3, openings/bays 2.5, features 2, materials/color 3.5, footprint fit 2.5 (mean 2.7)'}] |
| [79000340](79000340/README.md) | Old Brick Church | Athens | `fcbd4f5b-5dc5-43e2-bdb0-e88c40a6dc1e` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 2.5, openings/bays 2.5, features 2, materials/color 3, footprint fit 3 (mean 2.6)'}] |
| [80000343](80000343/README.md) | Brooks House | Brattleboro | `caa72be3-e208-4377-b7af-f680b2a4cc69` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 1.5, openings/bays 2, features 1.5, materials/color 2.5, footprint fit 1.5 (mean 1.8)'}] |
| [80000344](80000344/README.md) | Estey Organ Company Factory | Brattleboro | `be7bf0d7-ef80-477b-9867-74a7f03e40d8` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 2.5, openings/bays 2.0, features 1.5, materials/color 3.0, footprint fit 2.0 (mean 2.2)'}] |
| [82001707](82001707/README.md) | Christ Church | Guilford | `968a3b8e-f00f-4bb1-9799-e9efe729da31` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.0, openings/bays 2.5, features 2.5, materials/color 3.5, footprint fit 3.0 (mean 2.9)'}] |
| [82001708](82001708/README.md) | Guilford Center Meetinghouse | Guilford | `509c8c8b-0d38-4656-9cb5-e1c6f0f840c2` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 2.5, openings/bays 2.5, features 2.0, materials/color 3.5, footprint fit 2.0 (mean 2.5)'}] |
| [82001709](82001709/README.md) | Holbrook, Deacon John, House | Brattleboro | `7eaaa416-f7de-456f-b7e4-2770b66995cd` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 2.0, materials/color 3.5, footprint fit 3.0 (mean 2.9)'}] |
| [83003226](83003226/README.md) | Miss Bellows Falls Diner | Bellows Falls | `7827a67e-0e8a-483c-8601-c38b8b5822b9` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.0, openings/bays 2.5, features 2.0, materials/color 2.5, footprint fit 2.5 (mean 2.5)'}] |
| [83003227](83003227/README.md) | Londonderry Town House | South Londonderry | `21bd6981-e98e-43fb-84a3-6854f2e612c9` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.0, openings/bays 2.5, features 2.5, materials/color 3.5, footprint fit 3.5 (mean 3.0)'}] |
| [85000959](85000959/README.md) | Pond Road Chapel | Vernon | `05064004-d3de-425c-96e4-8ee8615b9032` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 4.0 (mean 3.3)'}] |
| [86001033](86001033/README.md) | Wheelock House | Townshend | `6ad8cf80-2aa5-48ec-afcd-77c40e99c9b0` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.0, openings/bays 3.5, features 2.5, materials/color 3.5, footprint fit 3.0 (mean 3.1)'}] |
| [88001466](88001466/README.md) | Dover Town Hall | Dover | `cec198c1-4538-44d8-8329-cebf42d114a6` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.0, openings/bays 2.5, features 2.5, materials/color 3.5, footprint fit 3.5 (mean 3.0)'}] |
| [88002162](88002162/README.md) | Adams Gristmill Warehouse | Rockingham | `81a8746e-51a2-46f9-ad83-c1bd7f65424e` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 2.5, openings/bays 2.0, features 1.5, materials/color 2.5, footprint fit 2.5 (mean 2.2)'}] |
| [88002164](88002164/README.md) | Bellows Falls Co-operative Creamery Complex | Rockingham | `9ca4c70c-2499-48a6-983c-970dfbda8790` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 1.5, openings/bays 1.5, features 1.0, materials/color 2.0, footprint fit 1.5 (mean 1.5)'}] |
| [90000815](90000815/README.md) | Milldean and Alexander--Davis House | Grafton | `60802894-45a1-4e3f-9626-7cb1601ecb6d` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 2.5, openings/bays 2.5, features 2.0, materials/color 3.5, footprint fit 2.5 (mean 2.6)'}] |
| [91001613](91001613/README.md) | Oak Hill Cemetery Chapel | Bellows Falls | `3b94698e-c6ad-4ff7-9c92-2e66add7535e` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 2.5, materials/color 3.0, footprint fit 3.5 (mean 3.1)'}] |
| [92000337](92000337/README.md) | District No. 1 Schoolhouse | Somerset | `c22e021b-3b26-4a76-92a1-a2968789ae0d` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.0, openings/bays 2.5, features 2.5, materials/color 3.5, footprint fit 3.0 (mean 2.9)'}] |
| [95000175](95000175/README.md) | Crawford, Theophilus, House | Putney | `389b5551-9057-4040-82f7-72bcd6705978` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 2.5, openings/bays 3.0, features 2.0, materials/color 3.5, footprint fit 2.0 (mean 2.6)'}] |
| [96001328](96001328/README.md) | Grout, Lewis, House | Brattleboro | `e9e2477b-c8c9-4f1c-8b60-e2021f6da1b0` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 2.0, openings/bays 2.5, features 1.5, materials/color 3.0, footprint fit 2.0 (mean 2.2)'}] |
| [99000537](99000537/README.md) | Hall, William A., House | Rockingham | `d97a4714-8204-4c20-bff0-6182063baf87` | held | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.0, openings/bays 3.0, features 2.5, materials/color 3.5, footprint fit 3.0 (mean 3.0)'}] |

## Census refs without a sculpt script yet

- 01001241 Scott Farm Historic District — status unmatched, held: district: 16 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 01001477 Bellows Falls Neighborhood Historic District — status unmatched, held: district: 223 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 02000030 Townshend State Park — status unmatched, held: district: 2 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 02000675 West Brattleboro Green Historic District — status unmatched, held: district: 17 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 03000737 Park Farm — status unmatched, held: tier B farm: Park Farm, 7 contributing; no Overture footprint within 600m of NRHP point in extract, not forced
- 04000982 Brattleboro Downtown Historic District (Boundary Increase) — status unmatched, held: district: 1 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 05000807 Grafton Post Office — status unmatched, held: tier A building: Grafton Post Office 1-story 3-bay; NRHP point ~200m north, small north-side Main St footprints not individually identifiable vs schoolhouse/neighbours, not forced
- 05000868 Grafton Distric Schoolhouse No. 2 — status unmatched, held: tier A building: Grafton District Schoolhouse No.2 2-story 2x4-bay; NRHP point ~200m north, footprint not individually identifiable among Main St cluster, not forced
- 05001236 Vernon District Schoolhouse No. 4 — status unmatched, held: tier A building: Vernon District Schoolhouse No.4 brick 3x6-bay; no footprint within 200m of published coordinates (NRHP point 3km south), not forced
- 05001237 Dickinson Estate Historic District — status unmatched, held: district: 11 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 06000140 Whitingham Village Historic District — status unmatched, held: district: 36 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 07000403 Bellows Falls Neighborhood Historic District (Boundary Increase) — status unmatched, held: district: 48 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 07001025 Bridge 19 — status unmatched, held: structure: tier S, never forced into a building footprint
- 07001346 Rockingham Village Historic District — status unmatched, held: district: 19 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 08000158 Tontine Building — status unmatched, held: tier B building: Tontine Building large 2-story I-house+ell; only 53/49m2 fragments near point, main footprint missing/split, not forced
- 08000386 Corse--Shippee House — status unmatched, held: tier B building: Corse--Shippee House 2.5-story Greek Revival + wing; no footprint within 450m of NRHP point, not forced
- 09000160 Homestead-Horton Neighborhood Historic District — status unmatched, held: district: 25 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 09000265 Westminster Terrace Historic District — status unmatched, held: district: 19 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 09000893 Williams Street Extension Historic District — status unmatched, held: district: 14 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 09000918 George-Pine-Henry Street Historic District — status unmatched, held: district: 24 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 10000171 Grafton Village Historic District — status unmatched, held: district: 95 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 10000766 Mechanicsville Historic District — status unmatched, held: district: 11 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 11000101 Middletown Rural Historic District — status unmatched, held: district: 15 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 15000423 Vermont Academy Campus Historic District — status unmatched, held: district: 12 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 15000583 Houghtonville Historic District — status unmatched, held: district: 13 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 73000201 Bartonsville Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 73000202 Creamery Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 73000203 Green River Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 73000204 Hall Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 73000205 Kidder Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 73000206 Scott Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 73000207 West Dummerston Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 73000208 Williamsville Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 73000209 Worrall Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 76000149 East Putney Brook Stone Arch Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 76000150 Follett Stone Arch Bridge Historic District — status unmatched, held: district: 0 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 76000151 Sacketts Brook Stone Arch Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 77000105 Simpsonville Stone Arch Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 77000106 West Townshend Stone Arch Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 80000389 Wilmington Village Historic District — status unmatched, held: district: 54 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 82001706 Bellows Falls Downtown Historic District — status unmatched, held: district: 37 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 83003225 Brattleboro Downtown Historic District — status unmatched, held: district: 54 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 83003228 Newfane Village Historic District — status unmatched, held: district: 73 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 84000428 Windham Village Historic District — status unmatched, held: district: 14 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 84003475 Moore and Thompson Paper Mill Complex — status unmatched, held: district: 18 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 84003478 Brattleboro Retreat — status unmatched, held: tier B complex: Brattleboro Retreat, 40 contributing buildings; polygon candidates are small fragments, main building not defensibly identifiable in extract, not forced
- 85003381 West Dover Village Historic District — status unmatched, held: district: 24 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 86000324 Putney Village Historic District — status unmatched, held: district: 111 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 86001502 West Townshend Village Historic District — status unmatched, held: district: 27 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 86001943 South Londonderry Village Historic District — status unmatched, held: district: 82 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 88001058 Westminster Village Historic District — status unmatched, held: district: 75 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 88001851 Saxtons River Village Historic District — status unmatched, held: district: 133 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 88002061 South Windham Village Historic District — status unmatched, held: district: 16 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 88002160 Bellows Falls Times Building — status unmatched, held: tier B building: Bellows Falls Times Building MRA #4; NRHP point offset west of Island, several merged commercial footprints near Bridge/Island not individually identifiable, not forced
- 88002161 Gas Station at Bridge and Island Streets — status unmatched, held: tier B building: Gas Station Bridge/Island MRA #5; identity ambiguous among merged Island commercial footprints, not forced
- 88002163 Howard Hardware Storehouse — status unmatched, held: tier B building: Howard Hardware Storehouse tetrahedral plan MRA #7; Text PDF not digitized, tetrahedral footprint not identifiable in extract, not forced
- 88002165 Robertson Paper Company Complex — status unmatched, held: tier B complex: Robertson Paper Co. Complex MRA #9, 3 contributing; large merged industrial footprints overlap creamery/other Island complexes, not forced
- 90001746 Medburyville Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 91001603 Williams River Route 5 Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 92000687 Stratton Mountain Lookout Tower — status unmatched, held: district: 1 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 92001174 South Newfane Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 93000431 Parker Hill Rural Historic District — status unmatched, held: district: 48 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 93000593 Canal Street--Clark Street Neighborhood Historic District — status unmatched, held: district: 72 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
- 95000374 Green River Crib Dam — status unmatched, held: structure: tier S, never forced into a building footprint
- 95001259 Rice Farm Road Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 98000431 Crows Nest — status unmatched, held: district: 4 contributing buildings; candidates are individual contributing buildings, no single footprint assigned (district-contributing modelling later)
