# Beltrami County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-beltrami-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 11 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 6
- Index counts: `{"entries": 11, "finished": 0, "held": 5, "queued": 0, "unmatched": 6, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [80001936](80001936/README.md) | Bemidji Carnegie Library | Bemidji | `2a3d2128-8b41-4e3b-85b0-a0a24a810172` | held | HELD | 3.4 |
| [80001937](80001937/README.md) | Saum Schools | Kelliher | `a7e5de27-9435-4b1b-b366-475fa9e788ef` | held | HELD | 3.4 |
| [88000566](88000566/README.md) | Park, David, House | Bemidji | `789df23f-4521-46cf-941f-223110f20945` | held | HELD | 3.2 |
| [88000673](88000673/README.md) | Great Northern Depot | Bemidji | `f12c2773-5f88-46d2-be99-6f7a634dbf00` | held | HELD | 3.2 |
| [88002083](88002083/README.md) | District No. 132 School | Pinewood | `e982ff52-bbf2-410f-8c70-db38c477b6e2` | held | HELD | 2.8 |

## Census refs without a sculpt script yet

- 13001144 Minnesota and International Railway Trestle at Blackduck — status unmatched, held: structure: tier S, never forced into a building footprint
- 76001046 Rabideau Civilian Conservation Corps (CCC) Camp — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88000204 Bunyan, Paul, and Babe the Blue Ox — status unmatched, held: object: tier S, never forced into a building footprint
- 88000665 Beltrami County Courthouse — status unmatched, held: NRHP point ~1km west of extant courthouse; only candidates score0 90m+; needs rematch at correct location
- 89001674 Lake Bemidji State Park CCC/NYA/Rustic Style Historic Resources — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 89001849 Nymore Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
