# Yancey County, North-Carolina — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-carolina-yancey-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census refs: 8 · index entries: 8 · sculpt scripts: 5 · canonical packaged scripts/models: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 8, "finished": 3, "held": 2, "queued": 0, "unmatched": 3, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [04000605](04000605/README.md) | Chase--Coletta House | Burnsville | `67991af7-45a8-402a-b314-2afac9cdf9f3` | held | HELD | 3.0 |
| [79001767](79001767/README.md) | Yancey County Courthouse | Burnsville | `5149a800-be3d-46d1-b036-7c2e50bcce70` | held | HELD | 3.1 |
| [82003535](82003535/README.md) | Nu-Wray Inn | Burnsville | `700995dc-a02b-4d89-bea5-155a31002545` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/4/3.5/3 = 3.50'}] |
| [90000545](90000545/README.md) | Citizens Bank Building | Burnsville | `1246e5a3-ff67-4e09-b809-09c499a17900` | finished | PASS | [{'label': 'Final', 'scores': '4/3.5/3.5/3.5/3 = 3.50'}] |
| [90001802](90001802/README.md) | McElroy, John Wesley, House | Burnsville | `983db2d8-dcef-4d0c-92ad-43640ce5da51` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/4/3.5 = 3.60'}] |

## Census refs without a sculpt script yet

- 01000420 Buck, David M., House — status unmatched, held: no candidate footprint within 300m of NRHP point
- 03000799 Yancey Collegiate Institute Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 08001391 Bald Creek Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
