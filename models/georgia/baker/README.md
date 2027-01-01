# Baker County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-baker-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 4, "finished": 0, "held": 2, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000534](01000534/README.md) | Notchaway Baptist Church and Cemetery | Newton | `f55c323f-2ec8-49e6-9aaa-8d276ff9db0c` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3 = 3.4'}] |
| [80004443](80004443/README.md) | Baker County Courthouse | Newton | `4e14b9c0-f4a2-4d9c-a8d9-b7239697c186` | held | HELD | [{'label': 'Final', 'scores': '3/3/3.5/3.5/3 = 3.2'}] |

## Census refs without a sculpt script yet

- 89002037 Tarver Plantation — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 90000105 Pine Bloom Plantation — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
