# Gilmer County, West-Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-gilmer-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 10 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 6
- Index counts: `{"entries": 10, "finished": 4, "held": 0, "queued": 0, "unmatched": 6, "publishableRefs": 4}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [91001012](91001012/README.md) | Little Kanawha Valley Bank | Glenville | `84857c7a-5aa8-4dc1-afc8-334cad37fa7d` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.0/3.5/3.5 = 3.40'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [91001729](91001729/README.md) | Arbuckle, John E., House | Glenville | `8f8b66a0-0bbc-4b9b-8c88-5d70b1caaa99` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.5/3.5/4.0 = 3.50'}] |
| [94000210](94000210/README.md) | Cedarville School | Cedarville | `ea375069-4675-448e-876e-921e6dee152d` | finished | PASS | [{'label': 'Final', 'scores': '3.0/2.5/2.5/3.0/3.5 = 2.90'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [98001480](98001480/README.md) | Whiting House | Glenville | `981cb929-b78f-48ff-8398-96bd15775866` | finished | PASS | [{'label': 'Final', 'scores': '3.0/2.5/3.0/3.5/3.0 = 3.00'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.0 = 3.40'}, {'label': 'Final', 'scores': '3.5/4.0/3.5/3.5/3.0 = 3.60'}] |

## Census refs without a sculpt script yet

- 79002575 Job's Temple — status unmatched, held: no defensible footprint: nearest candidate 84.6m score 25.0
- 97000783 Duck Run Cable Suspension Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 98001465 Gilmer County Poor Farm Infirmary — status unmatched, held: no defensible footprint: nearest candidate 191.7m score 14.9
- 98001469 Ruddell General Store — status unmatched, held: no defensible footprint: nearest candidate 8.3m score 31.7
- 98001476 Stouts Mill Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 98001477 Glenville Truss Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
