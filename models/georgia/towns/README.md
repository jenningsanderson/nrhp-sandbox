# Towns County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-towns-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 2, "finished": 0, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [85002087](85002087/README.md) | Towns County Jail | Hiawassee | `2fa577d7-e6e4-4096-b8ec-08c1ec734091` | held | HELD | [{'label': 'Final', 'scores': '4/4/4/4/2 = 3.60'}] |

## Census refs without a sculpt script yet

- 83000245 Young Harris College Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
