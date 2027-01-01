# Ritchie County, West-Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-ritchie-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 6, "finished": 1, "held": 2, "queued": 0, "unmatched": 3, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [04000916](04000916/README.md) | Ritchie County Courthouse | Harrisville | `d35fed13-bff8-48f2-84db-fb8f45d1b1df` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.0/3.5/3.0 = 3.30'}, {'label': 'Final', 'scores': '3.5/4.0/3.5/3.0/3.0 = 3.40'}] |
| [78002811](78002811/README.md) | Old Stone House | Pennsburo | `06529ef2-0fb4-45b6-870e-a2117f4f678b` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.0/3.0/2.5/3.0 = 3.00'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.0 = 3.40'}] |
| [96001570](96001570/README.md) | Harrisville Grade School | Harrisville | `96e3de5a-e4de-423d-bb43-85b7a9291c85` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |

## Census refs without a sculpt script yet

- 07000242 Pennsboro B&O Depot — status unmatched, held: no defensible footprint: nearest candidate 11.8m score 28.2
- 11000558 Harrisville Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 96000986 Bank of Cairo — status unmatched, held: no defensible footprint: nearest candidate 29.0m score 11.0
