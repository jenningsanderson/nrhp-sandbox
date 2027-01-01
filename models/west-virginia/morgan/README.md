# Morgan County, West-Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-morgan-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 18 · sculpt scripts: 8 · packages built: 8 · package failures: 0 · census refs without sculpt: 10
- Index counts: `{"entries": 18, "finished": 5, "held": 3, "queued": 1, "unmatched": 9, "publishableRefs": 5}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00001313](00001313/README.md) | Berkeley Springs Train Depot | Berkeley Springs | `15eaeeaa-270d-44fc-a518-0d482b51223b` | finished | PASS | [{'label': 'Final', 'scores': '4.0/3.5/3.5/3.5/4.0 = 3.70'}] |
| [03000350](03000350/README.md) | Hovermale, Clarence, House | Berkeley Springs | `6fcb31c0-8bba-4164-8517-0477ddabca57` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.0/3.5/3.0 = 3.30'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [100009542](100009542/README.md) | Paw Paw Old Mayor's Office and Jail | Paw Paw | `4486f11e-37b8-47c9-9a40-99a3cd320ad3` | held | HELD | [{'label': 'Final', 'scores': '3.0/2.5/2.5/3.0/3.5 = 2.90'}, {'label': 'Final', 'scores': '3.0/2.5/2.5/3.0/4.0 = 3.00'}] |
| [100010588](100010588/README.md) | Paw Paw Black School | Paw Paw | `0ed1c7d5-d531-4530-9ab9-13a794f45a45` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.0/2.5/3.5/3.0 = 3.00'}, {'label': 'Final', 'scores': '3.0/3.0/3.0/3.5/3.5 = 3.20'}] |
| [100011008](100011008/README.md) | Nixon, Senator P. E., House | Paw Paw | `be959f2d-a92e-4ffd-b422-18a8bcecb464` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.0/3.5/3.5/3.0 = 3.30'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.0 = 3.40'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.0 = 3.40'}] |
| [80004035](80004035/README.md) | Suit, Samuel Taylor, Cottage | Berkeley Springs | `930fc820-04cc-4372-bbef-83c58afc9417` | finished | PASS | [{'label': 'Final', 'scores': '4.0/3.0/3.5/3.5/3.5 = 3.50'}] |
| [83003247](83003247/README.md) | Dawson, T. H. B., House | Berkeley Springs | `4016739d-e1d3-4995-b793-8b2cbc17f165` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.0 = 3.40'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.0 = 3.40'}, {'label': 'Final', 'scores': '3.5/3.5/4.0/3.5/3.0 = 3.50'}] |
| [84003643](84003643/README.md) | Sloat-Horn-Rossell House | Berkeley Springs | `06f82ef9-9e68-4ea8-9a04-203e1a68eded` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.0/3.0 = 3.30'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.0 = 3.40'}, {'label': 'Final', 'scores': '3.5/3.5/4.0/3.5/3.0 = 3.50'}] |

## Census refs without a sculpt script yet

- 05001004 Morgan County Courthouse — status unmatched, held: demolished after 2006 fire, present courthouse 2008-2010; top candidate is not historic building, identity-wrong
- 09000245 Town of Bath Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100002853 New Deal Resources in Cacapon State Park Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100010184 Paw Paw Old Mayor's Office and Jail — status held, held: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted, iteration continues
- 100012204 Largent Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 100012205 Great Cacapon Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 76001943 Berkeley Springs State Park — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84003639 Quick, John Herbert, House — status unmatched, held: no defensible footprint: nearest candidate 6.2m score 33.8
- 86000896 Wright, Judge John W., Cottage — status unmatched, held: no defensible footprint: nearest candidate 7.0m score 33.0
- 98001470 Ambrose Chapel — status unmatched, held: no defensible footprint: nearest candidate 36.8m score 3.2
