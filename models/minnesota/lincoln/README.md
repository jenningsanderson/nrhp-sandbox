# Lincoln County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-lincoln-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 8, "finished": 2, "held": 3, "queued": 0, "unmatched": 3, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [77000753](77000753/README.md) | Lake Benton Opera House | Lake Benton | `3696eef0-6520-4a35-a66f-ba4dad76e937` | held | HELD | 3.0 |
| [80004539](80004539/README.md) | Drammen Farmers' Club | Lake Benton | `e1da3bfe-77f7-44c8-ada1-6881f707e41e` | held | HELD | 3.4 |
| [80004540](80004540/README.md) | Osbeck, Ernst, House | Lake Benton | `a755f9f4-870f-4c3a-b18f-61694f71066f` | held | HELD | 2.8 |
| [80004541](80004541/README.md) | Lincoln County Courthouse and Jail | Ivanhoe | `6612dc35-6351-42d1-8c06-746a4996d5ba` | finished | PASS | 3.8 |
| [82002979](82002979/README.md) | Lake Benton Opera House and Kimball Building (Boundary Increase) | Lake Benton | `3696eef0-6520-4a35-a66f-ba4dad76e937` | held | PASS | — |

## Census refs without a sculpt script yet

- 75000993 Danebod — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80002088 Lincoln County Fairgrounds — status unmatched, held: no candidate footprint within 300m of NRHP point
- 80002089 Tyler Public School — status unmatched, held: no defensible footprint: nearest candidate 159.4m score 0.0
