# Wheeler County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-wheeler-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 0
- Index counts: `{"entries": 3, "finished": 1, "held": 2, "queued": 0, "unmatched": 0, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [80001263](80001263/README.md) | Wheeler County Courthouse | Alamo | `cf6b7793-cc61-4bd2-a6ec-f9581c1444af` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}] |
| [84001301](84001301/README.md) | Woodland | Lumber City | `5d353ac9-ba88-4f9f-bed1-eacac4fb8cad` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/4/4 = 3.80'}] |
| [97000923](97000923/README.md) | Glenwood High School | Glenwood | `eb7daeff-d7da-4e2f-ac0f-9fc28388fd87` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/4 = 3.40'}] |
