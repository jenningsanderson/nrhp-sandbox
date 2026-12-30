# Chelan County, Washington — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `washington-chelan-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 45 · sculpt scripts: 13 · packages built: 13 · package failures: 0 · census refs without sculpt: 32
- Index counts: `{"entries": 45, "finished": 8, "held": 5, "queued": 0, "unmatched": 32, "publishableRefs": 8}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [04000953](04000953/README.md) | Wenatchee Fire Station #1 | Wenatchee | `93b233f3-8d4b-46a5-b0a7-8d693ad6c995` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}, {'label': 'Final', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}] |
| [100006805](100006805/README.md) | Burke-Hill Apartments | Wenatchee | `1795f33c-7f72-4f6b-8f6b-6cc85fb6b312` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.0, 'openings': 3.0, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}, {'label': 'Final', 'scores': "{'massing': 4.0, 'openings': 3.0, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}] |
| [73001865](73001865/README.md) | Wells House | Wenatchee | `917b152d-40e3-4d0b-b190-eff1c7509eaf` | held | HELD | [{'label': 'Initial', 'scores': "{'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.0}"}, {'label': 'Final', 'scores': "{'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.0}"}] |
| [73002277](73002277/README.md) | Burbank Homestead Waterwheel | Cashmere | `d0e0c808-65d5-462b-8b8d-49c48f91379f` | held | HELD | [{'label': 'Initial', 'scores': "{'massing': 2.0, 'openings': 3.5, 'features': 3.0, 'materials': 3.5, 'footprint': 1.5}"}, {'label': 'Final', 'scores': "{'massing': 2.0, 'openings': 3.5, 'features': 3.0, 'materials': 3.5, 'footprint': 1.5}"}] |
| [74000913](74000913/README.md) | Stehekin School | Stehekin | `7995faeb-c141-4f03-b8b4-fc57c603e336` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}, {'label': 'Final', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}] |
| [82004199](82004199/README.md) | Wenatchee Carnegie Library | Wenatchee | `5bf5daae-e1d5-40a2-89e6-508aff84b06b` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}, {'label': 'Final', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}] |
| [86000840](86000840/README.md) | Leavenworth Ranger Station | Leavenworth | `6f2a2439-2a18-4173-a65d-bd6c18a755bc` | held | HELD | [{'label': 'Initial', 'scores': "{'massing': 3.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5}"}, {'label': 'Final', 'scores': "{'massing': 3.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5}"}] |
| [90001913](90001913/README.md) | Tyee Mountain Lookout | Entait | `ada99daa-e9ae-4092-8c49-d75f7b07f346` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}, {'label': 'Final', 'scores': "{'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}] |
| [90001914](90001914/README.md) | Sugarloaf Peak Lookout | Leavenworth | `b64f2b91-93ee-48e6-bd93-f21dc45899b6` | held | HELD | [{'label': 'Initial', 'scores': "{'massing': 3.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}, {'label': 'Final', 'scores': "{'massing': 3.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}] |
| [91000160](91000160/README.md) | Lucerne Guard Station | Lucerne | `eda45cc5-afaf-4b12-a28f-480d3ed69f4e` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}, {'label': 'Final', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}] |
| [91001495](91001495/README.md) | Ruby Theater | Chelan | `23c3446b-c9db-47d4-87ce-6f89096a818d` | held | HELD | [{'label': 'Initial', 'scores': "{'massing': 3.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}, {'label': 'Final', 'scores': "{'massing': 3.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}] |
| [92000283](92000283/README.md) | St. Andrews Episcopal Church | Chelan | `7b08bfa4-ebc9-43f9-a3e9-bca1dbfd1e0b` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}, {'label': 'Final', 'scores': "{'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}] |
| [99000404](99000404/README.md) | Lord, Richard Hinton, House | Chelan | `63198117-35e8-4f38-918a-c9352fa6bd91` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 3.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}, {'label': 'Final', 'scores': "{'massing': 3.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}] |

## Census refs without a sculpt script yet

- 02001617  — status unmatched, held: —
- 08001200  — status unmatched, held: —
- 100006343  — status unmatched, held: —
- 13000505  — status unmatched, held: —
- 74000910  — status unmatched, held: —
- 74000912  — status unmatched, held: —
- 74000914  — status unmatched, held: —
- 74001941  — status unmatched, held: —
- 75001842  — status unmatched, held: —
- 77001331  — status unmatched, held: —
- 78002734  — status unmatched, held: —
- 82004196  — status unmatched, held: —
- 82004197  — status unmatched, held: —
- 82004198  — status unmatched, held: —
- 86000812  — status unmatched, held: —
- 88002739  — status unmatched, held: —
- 88003442  — status unmatched, held: —
- 88003443  — status unmatched, held: —
- 88003444  — status unmatched, held: —
- 88003445  — status unmatched, held: —
- 88003458  — status unmatched, held: —
- 88003459  — status unmatched, held: —
- 88003460  — status unmatched, held: —
- 88003461  — status unmatched, held: —
- 88003464  — status unmatched, held: —
- 90001912  — status unmatched, held: —
- 91000156  — status unmatched, held: —
- 91000158  — status unmatched, held: —
- 91000159  — status unmatched, held: —
- 92000281  — status unmatched, held: —
- 95000623  — status unmatched, held: —
- 98000847  — status unmatched, held: —

## Unmatched tier review (2026-12-29, these counties only)

Tier S = district/site/non-building, do not force footprint. Tier A = building near-miss score>=31, batch review only. Tier B = score 15-31. Tier C = score<15/none/remote. No rematch auto-accepted; tier recorded in index metadata.unmatchedTierReview.

Counts: S=9 A=3 B=7 C=13

- Tier S: 100006343 Brown’s First Addition Historic District, 02001617 Cottage Avenue Historic District, 08001200 Downtown Wenatchee Historic District, 88003442 Golden West Lodge Historic District, 88003443 High Bridge Ranger Station Historic District, 88002739 Lake Chelan Hydroelectric Power Plant, 98000847 Leavenworth National Fish Hatchery, 13000505 Leavenworth Ski Hill Historic District, 88003459 Sulphide--Frisco Cabin
- Tier A: 88003444 Flick Creek Shelter (31.6), 92000281 Horan, Michael, House (33.7), 77001331 U.S. Post Office and Annex (32.1)
- Tier B: 86000812 Chatter Creek Guard Station (27.4), 90001912 Chelan Butte Lookout (26.5), 74000910 Courtney Cabin (28.5), 91000158 Lake Wenatchee Residence No. 1200 (15.9), 88003460 Purple Point--Stehekin Ranger Station House (28.5), 91000159 Steliko Ranger Station (26.6), 91000156 Stevens Pass Guard Station (28.8)
- Tier C: 74000914 Black Warrior Mine, 74001941 Blewett Arrastra, 88003458 Bridge Creek Cabin--Ranger Station, 88003445 Bridge Creek Shelter, 74000912 Buckner Cabin, 82004198 Columbia River Bridge, 95000623 Columbia River Bridge at Wenatchee, 88003461 High Bridge Shelter (8.0), 78002734 Lucas Homestead, 88003464 Miller, George, House, 82004196 Penstock Bridge, 75001842 Rock Island Railroad Bridge, 82004197 West Monitor Bridge

Notable: 92000281 Horan 3.7m, 77001331 Post Office oversize 1823m2 candidate, 88003444 Flick Creek 9.5m; many Stehekin remote Tier C.
