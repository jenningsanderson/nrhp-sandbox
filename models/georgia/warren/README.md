# Warren County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-warren-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 4, "finished": 1, "held": 1, "queued": 0, "unmatched": 2, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02001214](02001214/README.md) | Warrenton Gymnasium--Auditorium | Warrenton | `2815bae6-c13d-43bb-abae-582fe9137686` | finished | PASS | 3.6 |
| [80001259](80001259/README.md) | Warren County Courthouse | Warrenton | `c32a0d95-8601-426f-bb34-8df8d9b522a5` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/4/3 = 3.40'}] |

## Census refs without a sculpt script yet

- 02000340 Warrenton Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79000750 Roberts-McGregor House — status unmatched, held: oversize merged candidates, likely demolished
