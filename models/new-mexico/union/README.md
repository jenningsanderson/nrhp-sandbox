# Union County, New-Mexico — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-mexico-union-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 11 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 6
- Index counts: `{"entries": 11, "finished": 0, "held": 5, "queued": 0, "unmatched": 6, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01001470](01001470/README.md) | Eklund Hotel | Clayton | `a14adf3b-f399-42b3-9b9b-cac916d6af89` | held | HELD | [{'label': 'Final', 'scores': '2/2/2/2/4 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/3/2.5/3/4 = 3.10'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3/3/4 = 3.40'}] |
| [02001550](02001550/README.md) | Clayton Public Library | Clayton | `e08d235b-befc-4a29-beb4-b1d4e12f7725` | held | HELD | [{'label': 'Final', 'scores': '2.5/2/2/2.5/4 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/3/2.5/3/4 = 3.10'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/4 = 3.20'}] |
| [06001252](06001252/README.md) | Luna Theater | Clayton | `e3f9b264-1dc9-4c5d-827c-2de23686bde2` | held | HELD | [{'label': 'Final', 'scores': '2/1.5/1.5/2.5/2.5 = 2.00'}, {'label': 'Re-Judge', 'scores': '2.5/2/2.5/2.5/2.5 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/2.5/3/2.5/2.5 = 2.70'}] |
| [87000726](87000726/README.md) | Folsom Hotel | Folsom | `5fbd04e9-8a72-4bd9-937d-adea92a70aa8` | held | HELD | [{'label': 'Final', 'scores': '2/1.5/1.5/2/2.5 = 1.90'}, {'label': 'Re-Judge', 'scores': '3/3/3/3.5/2.5 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/3.5/2.5 = 3.00'}] |
| [87000891](87000891/README.md) | Union County Courthouse | Clayton | `f22d1a01-075d-4283-a378-64d29465025f` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.5/2/2/3.5 = 2.50'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3/3.5 = 3.30'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3/3.5 = 3.30'}] |

## Census refs without a sculpt script yet

- 02001693 Goodson Memorial School — status unmatched, held: queued rematch: no candidate
- 08001138 Gate, Fence and Hollow Tree Shelter Designed by Dionicio Rodriguez — status unmatched, held: structure: tier S, never forced into a building footprint
- 100012378 Capulin Volcano National Monument Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000499 Rabbit Ears — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 96000264 Amistad Gymnasium — status unmatched, held: queued rematch: candidates 157-184m score0
- 96000269 Clayton Public Schools Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
