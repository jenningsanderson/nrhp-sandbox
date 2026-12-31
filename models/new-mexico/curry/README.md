# Curry County, New-Mexico — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-mexico-curry-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 12 · sculpt scripts: 11 · packages built: 11 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 12, "finished": 1, "held": 10, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [06001253](06001253/README.md) | Lyceum Theater | Clovis | `ce018255-3b68-4623-a4ee-1dd40f19fced` | held | HELD | [{'label': 'Final', 'scores': '3/2/2.5/3/4 = 2.90'}, {'label': 'Re-Judge', 'scores': '3/2.5/3/3/4 = 3.10'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/4 = 3.20'}] |
| [06001255](06001255/README.md) | State Theater | Clovis | `100ae7f7-5f00-4252-ba68-9bdf1d7b8bf7` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/2/3 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/2.5/2.5/2.5/3 = 2.70'}, {'label': 'Re-Judge', 'scores': '3/2.5/2.5/2.5/3 = 2.70'}] |
| [100001716](100001716/README.md) | Lincoln Jackson School | Clovis | `82c33227-f312-4a13-81ea-36c9bd3edbb3` | held | HELD | [{'label': 'Final', 'scores': '2.5/2/2/2.5/2.5 = 2.30'}, {'label': 'Re-Judge', 'scores': '3/2.5/2.5/2.5/2.5 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2.5 = 2.90'}] |
| [82003322](82003322/README.md) | Clovis Baptist Hospital | Clovis | `e5c322a6-983b-4cb8-b5ef-d9e2b204f47d` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3/3/3/4 = 3.30'}, {'label': 'Re-Judge', 'scores': '3.5/2.5/3/3/4 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/4 = 3.50'}] |
| [84000571](84000571/README.md) | Hotel Clovis | Clovis | `ae8582b9-9210-48ff-9c76-4a5fb5fdb796` | held | HELD | [{'label': 'Final', 'scores': '3/2.5/2/2.5/2 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/3/2.5/3/2 = 2.70'}, {'label': 'Re-Judge', 'scores': '3/2.5/3/3/2 = 2.70'}] |
| [84000573](84000573/README.md) | Old Clovis Post Office | Clovis | `8a90d587-e006-49d3-89aa-3d4c3a07a1d0` | held | HELD | [{'label': 'Final', 'scores': '2.5/2/2/2.5/2 = 2.20'}, {'label': 'Re-Judge', 'scores': '3/2.5/2.5/3/2 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/2.5/3/3/2 = 2.70'}] |
| [87000881](87000881/README.md) | Curry County Courthouse | Clovis | `95d8abe4-7381-4ab6-8061-1648c2afb01e` | held | HELD | [{'label': 'Final', 'scores': '2/2/1.5/2.5/2.5 = 2.10'}, {'label': 'Re-Judge', 'scores': '2.5/2.5/2/3/2.5 = 2.50'}, {'label': 'Re-Judge', 'scores': '2.5/2.5/2.5/3/2.5 = 2.60'}] |
| [87001110](87001110/README.md) | 1908 Clovis City Hall and Fire Station | Clovis | `4562d73a-f29e-4ce6-b31f-f87f62099eeb` | held | HELD | [{'label': 'Final', 'scores': '2.5/2/2/2/4 = 2.50'}, {'label': 'Re-Judge', 'scores': '3/2.5/3/3.5/4 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/3.5/3/3.5/4 = 3.40'}] |
| [87001111](87001111/README.md) | Clovis Central Fire Station | Clovis | `c5ac15ca-35c9-4a72-ba5c-0a5358574c23` | held | HELD | [{'label': 'Final', 'scores': '2.5/2/2/2.5/3 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/2.5/2.5/3/3 = 2.80'}, {'label': 'Re-Judge', 'scores': '2.5/3/3/3/3 = 2.90'}] |
| [87001112](87001112/README.md) | First Methodist Church of Clovis | Clovis | `65a5c5c0-b001-43c3-a78d-289d32ef1ea6` | held | HELD | [{'label': 'Final', 'scores': '2/2/1.5/2.5/3 = 2.20'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [95001451](95001451/README.md) | Santa Fe Passenger Depot--Clovis | Clovis | `27d97099-e046-4989-b792-22179d108214` | held | HELD | [{'label': 'Final', 'scores': '2.5/2/2/3/3 = 2.50'}, {'label': 'Re-Judge', 'scores': '3/3/3/3.5/3 = 3.10'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3/3.5/3 = 3.30'}] |

## Census refs without a sculpt script yet

- 08000573 Hillcrest Park Archway — status unmatched, held: structure: tier S, never forced into a building footprint
