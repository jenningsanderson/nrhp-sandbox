# Clallam County, Washington — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `washington-clallam-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 43 · sculpt scripts: 16 · packages built: 16 · package failures: 0 · census refs without sculpt: 27
- Index counts: `{"entries": 43, "finished": 10, "held": 6, "queued": 0, "unmatched": 27, "publishableRefs": 10}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [07000730](07000730/README.md) | Storm King Ranger Station | Port Angeles | `47135019-60ad-463e-a190-8c6e737ce568` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}, {'label': 'Final', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}] |
| [07000731](07000731/README.md) | Humes Ranch Cabin (Boundary Increase) | Port Angeles | `610d79fd-23cd-40b5-a925-7e9350ad5c22` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}, {'label': 'Final', 'scores': "{'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}] |
| [07000733](07000733/README.md) | Michael's Cabin | Port Angeles | `c1f4bd6f-fcc5-41e4-95f1-35b3dd9981d4` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}, {'label': 'Final', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}] |
| [07000736](07000736/README.md) | Dodger Point Fire Lookout | Port Angeles | `4ea0e0b2-17ed-4b95-8363-de75cd646114` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.5}"}, {'label': 'Final', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.5}"}] |
| [72001267](72001267/README.md) | Tatoosh Island | Olympic Peninsula | `7b5d9832-99a5-43e1-8e38-0f2319f84cfa` | held | HELD | [{'label': 'Initial', 'scores': "{'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.0}"}, {'label': 'Final', 'scores': "{'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.0}"}] |
| [79001033](79001033/README.md) | Rosemary Inn | Port Angeles | `db01d072-f24c-475c-b95d-973dbef26cf8` | held | HELD | [{'label': 'Initial', 'scores': "{'massing': 3.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5}"}, {'label': 'Final', 'scores': "{'massing': 3.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5}"}] |
| [86000956](86000956/README.md) | Naval Lodge Elks Building | Port Angeles | `2aafb56f-62ba-416c-a7fa-b84b6563ea05` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}, {'label': 'Final', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}] |
| [87001459](87001459/README.md) | Clallam County Courthouse | Port Angeles | `11b21084-cbed-4ce7-a0b0-f3a26a1e01cb` | held | HELD | [{'label': 'Initial', 'scores': "{'massing': 2.0, 'openings': 3.5, 'features': 3.0, 'materials': 3.5, 'footprint': 1.5}"}, {'label': 'Final', 'scores': "{'massing': 2.0, 'openings': 3.5, 'features': 3.0, 'materials': 3.5, 'footprint': 1.5}"}] |
| [87001939](87001939/README.md) | Paris, Joseph, House | Port Angeles | `7735a84c-5481-4e21-9cae-88463958466c` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}, {'label': 'Final', 'scores': "{'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}] |
| [87001942](87001942/README.md) | St. Andrew's Episcopal Church | Port Angeles | `27e72adc-ee37-459c-8fc3-f5630ad05086` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}, {'label': 'Final', 'scores': "{'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}] |
| [88000627](88000627/README.md) | Dungeness School | Dungeness | `8c21eaa8-9dd9-43d9-8d45-e942f0506585` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}, {'label': 'Final', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}] |
| [89000400](89000400/README.md) | Masonic Temple | Port Angeles | `8d1711bb-c277-4439-bd81-a8db5ecaa3f0` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}, {'label': 'Final', 'scores': "{'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}"}] |
| [89000401](89000401/README.md) | US Quarantine Station Surgeon's Residence | Sequim | `da0b6fbe-150a-4e0f-9620-aa9fff36ee69` | held | HELD | [{'label': 'Initial', 'scores': "{'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.0}"}, {'label': 'Final', 'scores': "{'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.0}"}] |
| [91000539](91000539/README.md) | Sekiu School | Sekiu | `a8fd4cbd-9b43-472b-ad0d-71651a1389a9` | finished | PASS | [{'label': 'Initial', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}, {'label': 'Final', 'scores': "{'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}"}] |
| [91000632](91000632/README.md) | Sequim Opera House | Sequim | `e9906eac-78c7-4053-9d43-ea7018b94f7f` | held | HELD | [{'label': 'Initial', 'scores': "{'massing': 3.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5}"}, {'label': 'Final', 'scores': "{'massing': 3.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5}"}] |
| [93000363](93000363/README.md) | Aircraft Warning Service Observation Tower | Agnew | `b6366024-d2c0-4b8a-a42d-7fa34b5cb3f3` | held | HELD | [{'label': 'Initial', 'scores': "{'massing': 2.5, 'openings': 3.5, 'features': 3.0, 'materials': 3.5, 'footprint': 2.0}"}, {'label': 'Final', 'scores': "{'massing': 2.5, 'openings': 3.5, 'features': 3.0, 'materials': 3.5, 'footprint': 2.0}"}] |

## Census refs without a sculpt script yet

- 07000712  — status unmatched, held: —
- 07000713  — status unmatched, held: —
- 07000714  — status unmatched, held: —
- 07000715  — status unmatched, held: —
- 07000716  — status unmatched, held: —
- 07000720  — status unmatched, held: —
- 07000721  — status unmatched, held: —
- 07000723  — status unmatched, held: —
- 07000724  — status unmatched, held: —
- 07000725  — status unmatched, held: —
- 07000726  — status unmatched, held: —
- 07000728  — status unmatched, held: —
- 07000732  — status unmatched, held: —
- 07000735  — status unmatched, held: —
- 07000739  — status unmatched, held: —
- 11000259  — status unmatched, held: —
- 76001879  — status unmatched, held: —
- 77001332  — status unmatched, held: —
- 82004200  — status unmatched, held: —
- 82004201  — status unmatched, held: —
- 83003321  — status unmatched, held: —
- 87001938  — status unmatched, held: —
- 88002741  — status unmatched, held: —
- 88002742  — status unmatched, held: —
- 88002746  — status unmatched, held: —
- 92001591  — status unmatched, held: —
- 93001338  — status unmatched, held: —

## Unmatched tier review (2026-12-29, these counties only)

Tier S = district/site/non-building, do not force footprint. Tier A = building near-miss score>=31, batch review only. Tier B = score 15-31. Tier C = score<15/none/remote. No rematch auto-accepted; tier recorded in index metadata.unmatchedTierReview.

Counts: S=10 A=3 B=1 C=13

- Tier S: 07000713 Eagle Ranger Station, 07000714 Elkhorn Guard Station, 07000716 Elwha Ranger Station, 88002741 Elwha River Hydroelectric Power Plant, 88002742 Glines Canyon Hydroelectric Power Plant, 93001338 New Dungeness Light Station, 07000720 Olympic National Park Headquarters Historic District, 11000259 Port Angeles Civic Historic District, 07000723 Roose, Peter, Homestead, 07000724 Singer's Lake Crescent Tavern
- Tier A: 88002746 Emery Farmstead (34.0), 83003321 U.S. Post Office (31.9), 07000739 Wendel Property (33.0)
- Tier B: 07000732 Altair Campground Community Kitchen (24.0)
- Tier C: 92001591 Beaver School, 87001938 Blue Mountain School, 07000712 Canyon Creek Shelter, 82004201 Dungeness River Bridge (8.0), 07000735 Elwah Campground Community Kitchen, 82004200 Elwha River Bridge, 07000715 Fifteen Mile Shelter, 77001332 Humes Ranch Cabin, 07000721 Hyak Shelter, 76001879 McAlmond House, 07000725 North Fork Sol Duc Shelter, 07000726 Pyramid Peak Aircraft Warning Service Lookout, 07000728 Three Forks Shelter

Notable: 88002746 Emery Farmstead complex ambiguity, 83003321 Post Office candidate named Richard B. Anderson Federal Building, 77001332 Humes candidate already matched to 07000731 — do not force.
