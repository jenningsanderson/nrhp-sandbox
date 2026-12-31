# Owyhee County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-owyhee-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 11 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 7
- Index counts: `{"entries": 11, "finished": 2, "held": 2, "queued": 0, "unmatched": 7, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [78001089](78001089/README.md) | Poison Creek Stage Station | Homedale | `647b3711-6d46-454a-bb4e-a81615452244` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/4.0 = 3.60'}] |
| [82000356](82000356/README.md) | Bruneau Episcopal Church | Bruneau | `87f44b3d-b526-40cd-92c7-97fc090ff768` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [82000357](82000357/README.md) | Owyhee County Courthouse | Murphy | `12876172-8bb0-4edf-bed2-c6961038938f` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.0/3.0/3.0/2.5 = 3.00'}, {'label': 'Final', 'scores': '3/4/3.5/3.5/2 = 3.20'}] |
| [91000989](91000989/README.md) | Noble Horse Barn | Murphy | `52e32da9-3f78-4412-ae78-a2a5a3c5e941` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.5/3.5/2.5/2.5 = 3.00'}, {'label': 'Final', 'scores': '3.5/3.5/4/3.5/2.5 = 3.40'}] |

## Census refs without a sculpt script yet

- 72000444 Camp Lyon Site — status unmatched, held: site: tier S, never forced into a building footprint
- 72000445 Camp Three Forks — status unmatched, held: site: tier S, never forced into a building footprint
- 72000446 Silver City Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 76000679 Delamar Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78001090 Bernard's Ferry — status unmatched, held: site: tier S, never forced into a building footprint
- 82002514 Wickahoney Post Office and Stage Station — status unmatched, held: no candidate footprint within 300m of NRHP point
- 99001477 Gusman, James E., and Emma, Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
