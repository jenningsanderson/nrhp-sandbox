# Lane County, Kansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `kansas-lane-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 2, "finished": 1, "held": 0, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [14000829](14000829/README.md) | Schwartz, Alexander & Anna, Farm | Dighton | `aebd5b6d-22d0-432b-b793-6b0d8cbb045b` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/3/4 = 3.60'}] |

## Census refs without a sculpt script yet

- 05000978 Lane County Community High School — status unmatched, held: footprint fragmented strips, no defensible U-plan school footprint
