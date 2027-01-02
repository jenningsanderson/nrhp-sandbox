# Montgomery County, North-Carolina — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-carolina-montgomery-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census refs: 6 · index entries: 6 · sculpt scripts: 3 · canonical packaged scripts/models: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 6, "finished": 2, "held": 1, "queued": 0, "unmatched": 3, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [06000720](06000720/README.md) | Hotel Troy | Troy | `2221dd40-07aa-4ad4-a602-50e83d68539a` | held | HELD | 2.6 |
| [100012160](100012160/README.md) | Lane's Chapel Methodist Church and Cemetery | New London (Eldorado Township) | `3fb0097b-dd11-4320-b91c-114758a33420` | finished | PASS | 3.8 |
| [79001737](79001737/README.md) | Montgomery County Courthouse | Troy | `40a06d5f-fe8b-4d6f-9b59-de9b4b39ffeb` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3.5/4/4 = 3.50'}] |

## Census refs without a sculpt script yet

- 05001447 Mount Gilead Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 06000719 Troy Residential Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 13000699 Star Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
