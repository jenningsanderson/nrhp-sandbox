# Jackson County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-jackson-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 5, "finished": 0, "held": 3, "queued": 1, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [77000747](77000747/README.md) | Jackson County Courthouse | Jackson | `26656da9-0e35-4131-b3e2-22ab26a87a62` | held | HELD | 3.1 |
| [86003604](86003604/README.md) | Moore, George M., Farmstead | Jackson | `367368d2-537c-49e4-9999-b9816b91c384` | held | HELD | 2.3 |
| [89000157](89000157/README.md) | Church of the Sacred Heart (Catholic) | Heron Lake | `a21c0047-4923-4672-b58f-2677d04996b7` | held | HELD | 2.2 |

## Census refs without a sculpt script yet

- 87002155 Jackson Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88002082 District No. 92 School — status queued, held: matched candidate score 16.4 dist 23.6m area 107.7m2; sculpt in progress this run
