# Union County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-union-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 5, "finished": 1, "held": 2, "queued": 0, "unmatched": 2, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [79000749](79000749/README.md) | Walasi-Yi Inn | Blairsville | `60f1e2d9-173b-4a14-a509-36d68b7e81ac` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}] |
| [80001249](80001249/README.md) | Old Union County Courthouse | Blairsville | `f92bafa7-3428-4b12-8280-f9e8a821d583` | finished | PASS | [{'label': 'Final', 'scores': '3/4/4/4/4 = 3.80'}] |
| [85002088](85002088/README.md) | Union County Jail | Blairsville | `d2e99f6c-a2a5-4a53-8e13-3085aa11ba5d` | held | HELD | [{'label': 'Final', 'scores': '4/4/4/4/2 = 3.60'}] |

## Census refs without a sculpt script yet

- 01001181 Raburn--Casteel House — status unmatched, held: all score0 nearest63m ambiguous
- 100001455 Nottely Hydroelectric Project — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
