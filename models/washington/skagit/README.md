# Skagit County, Washington — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `washington-skagit-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 31 · sculpt scripts: 16 · packages built: 16 · package failures: 0 · census refs without sculpt: 15
- Index counts: `{"entries": 31, "finished": 14, "held": 2, "queued": 0, "unmatched": 15, "publishableRefs": 14}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [04001369](04001369/README.md) | Wilson Hotel | Anacortes | `e72b0154-f23a-4a54-844a-883ac25d73ff` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}, {'label': 'Final', 'scores': "{'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}] |
| [100004790](100004790/README.md) | Fraternal Order of Eagles Hall-Anacortes | Anacortes | `66418501-2750-4dc5-b0b4-d1855d8dae14` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.5}"}, {'label': 'Final', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.5}"}] |
| [10001021](10001021/README.md) | President Hotel | Mount Vernon | `e0f7e5a2-d950-495f-a950-382965702e0c` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}, {'label': 'Final', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}] |
| [100010917](100010917/README.md) | Hoogdal School | Sedro Woolley | `85c7a44c-fbb3-47b6-b945-cd1199fc850f` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.0, 'openings': 3.0, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}, {'label': 'Final', 'scores': "{'massing': 4.0, 'openings': 3.0, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}] |
| [72001270](72001270/README.md) | W. T. PRESTON (snagboat) | Anacortes | `8524de9c-3fcc-436f-a5dc-22bfd2f6b1de` | held | HELD | [{'label': 'Initial', 'scores': "{'massing': 3.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5}"}, {'label': 'Final', 'scores': "{'massing': 3.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5}"}] |
| [77001357](77001357/README.md) | Anacortes Public Library | Anacortes | `c22802a2-3d67-4186-ac28-411a70fef855` | held | HELD | [{'label': 'Initial', 'scores': "{'massing': 3.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5}"}, {'label': 'Final', 'scores': "{'massing': 3.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5}"}] |
| [77001358](77001358/README.md) | Skagit City School | Mount Vernon | `febf5d98-764c-48f8-9749-725a23164aff` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}, {'label': 'Final', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}] |
| [82004286](82004286/README.md) | Burlington Carnegie Library | Burlington | `2c0dbefd-8f7e-40ad-8430-380ddd036a40` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}, {'label': 'Final', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}] |
| [87001184](87001184/README.md) | Hidden Lake Peak Lookout | Marblemount | `f0e86f81-35d1-4a2a-aea3-a7dd740ef4d2` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}, {'label': 'Final', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}] |
| [87001935](87001935/README.md) | Great Northern Depot | Anacortes | `39bf1f07-9542-465b-82ee-ea5857efbd01` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}, {'label': 'Final', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}] |
| [87001967](87001967/README.md) | Semar Block | Anacortes | `90097079-d2ca-4833-9e14-800a1f1c8af8` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}, {'label': 'Final', 'scores': "{'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}] |
| [87001987](87001987/README.md) | Lincoln Theater and Commercial Block | Mt. Vernon | `cebb2602-1fc3-4a72-9229-ddb936894291` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}, {'label': 'Final', 'scores': "{'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}] |
| [88003462](88003462/README.md) | Backus--Marblemount Ranger Station House No. 1009 | Marblemount | `11046ae5-1b88-42ea-a49f-60e03a447954` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}, {'label': 'Final', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}] |
| [88003463](88003463/README.md) | Backus--Marblemount Ranger Station House No. 1010 | Marblemount | `ee5f21e3-2456-4629-bacf-4845bac70188` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}, {'label': 'Final', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}] |
| [90001863](90001863/README.md) | Bethsaida Swedish Evangelical Lutheran Church Parsonage | La Conner | `c6f4ac83-c2d3-4728-8600-e106562d4d02` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}, {'label': 'Final', 'scores': "{'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}] |
| [91000655](91000655/README.md) | US Post Office--Sedro Woolley Main | Sedro Woolley | `ade9a455-b4d1-43c0-823b-f822ff8e9b6f` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}, {'label': 'Final', 'scores': "{'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}] |

## Census refs without a sculpt script yet

- 10001043  — status unmatched, held: —
- 100010694  — status unmatched, held: —
- 74001977  — status unmatched, held: —
- 76001906  — status unmatched, held: —
- 81000589  — status unmatched, held: —
- 82004285  — status unmatched, held: —
- 87001943  — status unmatched, held: —
- 87001949  — status unmatched, held: —
- 88002736  — status unmatched, held: —
- 88002745  — status unmatched, held: —
- 88003453  — status unmatched, held: —
- 88003455  — status unmatched, held: —
- 88003456  — status unmatched, held: —
- 88003457  — status unmatched, held: —
- 90000588  — status unmatched, held: —

## Unmatched tier review (2026-12-29, these counties only)

Tier S = district/site/non-building, do not force footprint. Tier A = building near-miss score>=31, batch review only. Tier B = score 15-31. Tier C = score<15/none/remote. No rematch auto-accepted; tier recorded in index metadata.unmatchedTierReview.

Counts: S=5 A=3 B=1 C=6

- Tier S: 100010694 Burrows Island Light Station, 88003453 Gilbert's Cabin, 74001977 La Conner Historic District, 88002736 Lower Baker River Hydroelectric Power Plant, 10001043 Northern State Hospital
- Tier A: 87001949 California Fruit Store (33.2), 87001943 Marine Supply and Hardware Complex (33.9), 88002745 Minkler, Birdsey D., House (33.8)
- Tier B: 81000589 Causland Park (21.4)
- Tier C: 76001906 Baker River Bridge (8.0), 82004285 Deception Pass, 90000588 LA MERCED, 88003457 Rock Cabin, 88003456 Swamp--Meadow Cabin East, 88003455 Swamp--Meadow Cabin West

Notable Tier A traps: 87001943 Marine Supply complex, 88002745 Minkler candidate named Lyman Town Hall (reuse), 87001949 California Fruit Store 5.1m.
