# Wright County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-wright-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 9 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 9, "finished": 2, "held": 4, "queued": 0, "unmatched": 3, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [77000569](77000569/README.md) | Eagle Grove Public Library | Eagle Grove | `da4fc35a-54f8-4884-a6cf-044de7eb657e` | held | HELD | 2.9 |
| [81000277](81000277/README.md) | Wright County Courthouse | Clarion | `7c0410eb-ab52-449c-a5da-3448f0c7d4d5` | finished | HELD | 3.5 |
| [88000926](88000926/README.md) | Burlington, Cedar Rapids and Northern Railroad Passenger Station | Clarion | `b28838a8-235b-4676-b5b9-09948a3891ca` | held | HELD | 3.1 |
| [92001744](92001744/README.md) | Burlington, Cedar Rapids & Northern Passenger Depot--Dows | Dows | `83d51e0c-ebb4-43d8-88d6-85f4a63298c4` | held | HELD | 3.0 |
| [93001545](93001545/README.md) | Quasdorf Blacksmith and Wagon Shop | Dows | `a6030e9a-ef3b-4978-a4da-2202201bc212` | finished | PASS | 3.6 |
| [98001323](98001323/README.md) | Fillmore Block | Dows | `7220d2a0-4c1c-4510-a12e-0423611fd699` | held | HELD | 3.1 |

## Census refs without a sculpt script yet

- 98000455 Cornelia Lake Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 98000456 Goldfield Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 98000457 Boone River Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
