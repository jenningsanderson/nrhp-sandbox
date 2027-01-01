# Tyler County, West-Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-tyler-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 10 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 8
- Index counts: `{"entries": 10, "finished": 2, "held": 0, "queued": 0, "unmatched": 8, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [72001292](72001292/README.md) | Sistersville City Hall | Sistersville | `ff53db59-703a-4702-ae06-b6cfbb6a735b` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.0/3.0/3.5/3.5 = 3.20'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [73001924](73001924/README.md) | Durham, E. A., House | Sistersville | `34f1bac3-916f-4046-be06-7077880a506a` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.0/4.0/3.0 = 3.30'}, {'label': 'Final', 'scores': '3.5/3.0/3.5/4.0/3.0 = 3.40'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/4.0/3.0 = 3.50'}] |

## Census refs without a sculpt script yet

- 72001293 Wells Inn — status unmatched, held: no defensible footprint: nearest candidate 170.0m score 25.0
- 75001899 Sistersville Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80004044 Tyler County Courthouse and Jail — status unmatched, held: no defensible footprint: nearest candidate 15.5m score 24.5
- 86000054 Wells--Schaff House — status unmatched, held: no defensible footprint: nearest candidate 26.9m score 13.1
- 87001176 Wells, William, House — status unmatched, held: no defensible footprint: nearest candidate 19.3m score 20.7
- 91000447 Wells--Twyford House — status unmatched, held: no defensible footprint: nearest candidate 17.3m score 22.7
- 93000613 Middlebourne Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 99001404 Friendly City Building and Jail — status unmatched, held: no defensible footprint: nearest candidate 37.3m score 2.7
