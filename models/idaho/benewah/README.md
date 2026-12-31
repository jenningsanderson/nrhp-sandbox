# Benewah County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-benewah-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 8, "finished": 1, "held": 3, "queued": 0, "unmatched": 4, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [11000699](11000699/README.md) | St. Maries Masonic Temple No. 63 | St. Maries | `c0acdd1e-dbf7-43be-a1e1-80c98594b6de` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.0/3.5/3.5/2.5 = 3.20'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [75000623](75000623/README.md) | Coeur d'Alene Mission of the Sacred Heart | Desmet | `e0f14e36-6d92-4577-ba93-077bd02a3172` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/2.5/2.5 = 3.10'}, {'label': 'Final', 'scores': '4/3.5/3.5/3.5/2.5 = 3.40'}] |
| [79000774](79000774/README.md) | Kootenai Inn | St. Maries | `70422949-3847-4397-8ba9-f434bb6d21d3` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.0/2.5/3.0/3.5 = 3.00'}, {'label': 'Final', 'scores': '3/3.5/3.5/3/3.5 = 3.30'}] |
| [87001580](87001580/README.md) | Benewah County Courthouse | St. Maries | `61818c54-ab99-4613-a881-4e3fd9d8371d` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4.0/3.5/3.5/4.0 = 3.70'}] |

## Census refs without a sculpt script yet

- 84001010 St. Maries 1910 Fire Memorial — status unmatched, held: site: tier S, never forced into a building footprint
- 94000632 Chatcolet CCC Picnic and Camping Area — status unmatched, held: no defensible footprint: nearest candidate 119.1m score 30.0
- 94001587 Plummer Point CCC Picnic and Hiking Area — status unmatched, held: no defensible footprint: nearest candidate 253.7m score 30.0
- 94001588 Rocky Point CCC Properties — status unmatched, held: no defensible footprint: nearest candidate 300.5m score 0.0
