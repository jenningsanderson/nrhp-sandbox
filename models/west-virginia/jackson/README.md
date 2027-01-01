# Jackson County, West-Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-jackson-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 11 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 7
- Index counts: `{"entries": 11, "finished": 4, "held": 0, "queued": 0, "unmatched": 7, "publishableRefs": 4}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100012517](100012517/README.md) | Hutchinson-Parsons-Fulk Mail Pouch Barn | Sandyville | `6d749933-97f5-4a35-8988-71fb7235df77` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.0/3.5/4.0 = 3.40'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.0/4.0 = 3.50'}] |
| [80004023](80004023/README.md) | Armstrong House | Ripley | `14dbc22f-3348-4820-8ece-bf76ba230dfb` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.0/4.0/3.5 = 3.50'}] |
| [85001551](85001551/README.md) | Rankin Octagonal Barn | Silverton | `15244132-1393-4ffd-bc2c-4700f19e274d` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.0/3.0/3.5 = 3.30'}, {'label': 'Final', 'scores': '4.0/3.5/3.5/3.5/3.5 = 3.60'}] |
| [98000286](98000286/README.md) | Otterbein Church | Evans | `1e372535-9642-4314-8c38-0001326dd3bc` | finished | PASS | [{'label': 'Final', 'scores': '4.0/4.0/3.5/4.0/3.5 = 3.80'}] |

## Census refs without a sculpt script yet

- 04000919 Ripley Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 05001007 Faber Double--Crib Barn — status unmatched, held: no defensible footprint: nearest candidate 31.1m score 8.9
- 07000243 Ravenswood "Old Town" Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79002582 Staats Mill Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 81000602 Sarvis Fork Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 85003409 Lemley--Wood--Sayer House — status unmatched, held: no defensible footprint: nearest candidate 14.1m score 25.9
- 92001482 Clerc--Carson House — status unmatched, held: no defensible footprint: nearest candidate 423.6m score 0.0
