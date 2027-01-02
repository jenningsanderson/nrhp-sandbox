# Hyde County, North-Carolina — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-carolina-hyde-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census refs: 11 · index entries: 11 · sculpt scripts: 2 · canonical packaged scripts/models: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 9
- Index counts: `{"entries": 11, "finished": 1, "held": 1, "queued": 0, "unmatched": 9, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [77000110](77000110/README.md) | Ocracoke Light Station | Ocracoke | `7630558d-676d-495f-b326-8d8e8c845a42` | finished | PASS | [{'label': 'Final', 'scores': '4/3.5/4/4/3.5 = 3.80'}] |
| [78001960](78001960/README.md) | Inkwell | Lake Landing | `282c759e-5997-454e-b7af-bf26aeff39e0` | held | HELD | 3.1 |

## Census refs without a sculpt script yet

- 100008848 Davis School — status unmatched, held: no defensible footprint: nearest candidate 142.7m score 0.0
- 77001002 Wynne's Folly — status unmatched, held: no defensible footprint: nearest candidate 159.5m score 0.0
- 79001726 Hyde County Courthouse — status unmatched, held: no defensible footprint: nearest candidate 140.7m score 0.0
- 80002849 Lake Mattamuskeet Pump Station — status unmatched, held: structure: tier S, never forced into a building footprint
- 85001448 Fairfield Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85001670 Credle, George V., House and Cemetery — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86000786 Lake Landing Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86001641 Swindell, Albin B., House and Store — status unmatched, held: no candidate footprint within 300m of NRHP point
- 90001465 Ocracoke Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
