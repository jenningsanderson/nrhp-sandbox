# Mingo County, West-Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-mingo-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 8, "finished": 1, "held": 2, "queued": 0, "unmatched": 5, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02000899](02000899/README.md) | Elven C. Smith House | Williamson | `2e69bf91-32af-4209-bc5c-8dddcb4a6f18` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/4.0/3.0 = 3.50'}] |
| [80004297](80004297/README.md) | Coal House | Williamson | `6d342b2b-8fa7-48b8-beaf-9b9079752df8` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/4/1 = 3.00'}, {'label': 'Final', 'scores': '4.0/3.5/3.5/4.0/1.0 = 3.20'}] |
| [97000265](97000265/README.md) | Mountaineer Hotel | Williamson | `b0bdaf20-e25e-4ca7-aeef-2e155dff885b` | held | HELD | [{'label': 'Final', 'scores': '2/3/3/4/2 = 2.80'}, {'label': 'Final', 'scores': '2.0/3.5/3.5/4.0/2.0 = 3.00'}] |

## Census refs without a sculpt script yet

- 06001045 Williamson Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 11000930 Williamson Field House — status unmatched, held: no defensible footprint: nearest candidate 466.4m score 0.0
- 80004033 Hatfield Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 90001989 Price, R. T., House — status unmatched, held: no defensible footprint: nearest candidate 451.4m score 0.0
- 93000303 Matewan Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
