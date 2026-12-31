# Boone County, West-Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-boone-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 4, "finished": 1, "held": 1, "queued": 0, "unmatched": 2, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [07000779](07000779/README.md) | Madison National Bank | Madison | `59de5a41-9462-41d4-82ae-f261f84e90d9` | held | HELD | [{'label': 'Final', 'scores': '3.5/2.5/3.0/3.0/3.0 = 3.00'}, {'label': 'Final', 'scores': '3.5/3.5/3.0/3.5/3.5 = 3.40'}] |
| [81000596](81000596/README.md) | Boone County Courthouse | Madison | `5ca678da-b856-4c1d-bc1f-19a1c793f2f1` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.0/3.0/3.0/2.5 = 2.90'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |

## Census refs without a sculpt script yet

- 00000292 Nellis Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 13000955 Whitesville School — status unmatched, held: no defensible footprint: nearest candidate 369.0m score 15.9
