# Yazoo County, Mississippi — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `mississippi-yazoo-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 12 · sculpt scripts: 7 · census refs without sculpt: 5
- Index counts: `{"entries": 12, "finished": 2, "held": 5, "queued": 0, "unmatched": 5, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [05000623](05000623/README.md) | Mosely--Woods House | Yazoo City | `d9ad125b-6896-43c8-ada2-0737904f7627` | held | HELD | 3.0 |
| [05001558](05001558/README.md) | Afro-American Sons and Daughters Hospital | Yazoo City | `cb3ea107-51d0-483b-b24a-f0ef70894107` | finished | PASS | 3.6 |
| [11000474](11000474/README.md) | Rosedale Plantation | Vaughan | `5c1c6384-530d-4992-a838-ff0b78694f0c` | held | HELD | 3.4 |
| [75001062](75001062/README.md) | Ricks Memorial Library | Yazoo City | `13e293a4-f248-49f4-bac3-da30857e97d1` | held | HELD | 3.0 |
| [88001584](88001584/README.md) | Home Place | Benton | `767644cd-1e18-494c-8dcc-095757bb3ce6` | held | HELD | 3.2 |
| [93000207](93000207/README.md) | Oakes, Augustus J., House | Yazoo City | `fa2e1469-7dec-4e9f-8f96-873505dbd2a4` | finished | PASS | 3.8 |
| [93000580](93000580/README.md) | Hart, Big John, House | Yazoo City | `6f1ac0db-1a36-460f-beb3-c5e525b32bf6` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 01001479 Bull Homestead — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100003947 Woolwine, J.W., Homes — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100003948 Lindsey Lawn Apartments — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 73001033 Casey Jones Wreck Site — status unmatched, held: site: tier S, never forced into a building footprint
- 79001342 Yazoo City Town Center Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
