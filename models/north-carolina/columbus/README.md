# Columbus County, North Carolina — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-carolina-columbus-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 7, "finished": 0, "held": 2, "queued": 1, "unmatched": 4, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [78001940](78001940/README.md) | Powell House | Fair Bluff | `8046c393-2208-4cc5-964c-0db4163f7542` | held | HELD | 2.2 |
| [79001695](79001695/README.md) | Columbus County Courthouse | Whiteville | `af4de39f-6043-416b-a177-3d6797a8b3ab` | held | HELD | 2.5 |

## Census refs without a sculpt script yet

- 100008183 Westside High School — status unmatched, held: no candidate footprint within 300m of NRHP point
- 14000492 Black Rock Plantation House — status unmatched, held: no defensible footprint: nearest candidate 143.1m score 0.0
- 15000899 Tabor City Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 15000955 Culbreth, Dr. Neil and Nancy Elizabeth, House — status queued, held: matched nearest 10.2m score 29.8 (assumptive, identity to confirm), no sculpt yet - tranche ended
- 83001842 Lake Waccamaw Depot — status unmatched, held: no candidate footprint within 300m of NRHP point
