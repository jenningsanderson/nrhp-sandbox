# Cherokee County, North-Carolina — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-carolina-cherokee-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census refs: 10 · index entries: 10 · sculpt scripts: 5 · canonical packaged scripts/models: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 10, "finished": 1, "held": 4, "queued": 0, "unmatched": 5, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02000962](02000962/README.md) | First Baptist Church | Andrews | `824d0e09-ff99-4e68-86ca-1dbc3e27590e` | held | HELD | 2.9 |
| [75001247](75001247/README.md) | Walker's Inn | Andrews | `5b81a549-6e91-43a9-aed5-3e8b77f198a1` | held | HELD | 3.1 |
| [79001692](79001692/README.md) | Cherokee County Courthouse | Murphy | `3a5a9da4-853e-499c-8697-6fa8ecdf3721` | held | HELD | 2.6 |
| [82001293](82001293/README.md) | Cover, Franklin Pierce, House | Andrews | `a4f91682-24f9-44e4-9e69-21286682252e` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3 = 3.40'}] |
| [90001372](90001372/README.md) | Cooper, Robert Lafayette, House | Murphey | `4312fe5b-67fb-4226-a5e9-0ab8cb6b3a37` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3.5/3/4 = 3.50'}] |

## Census refs without a sculpt script yet

- 100001459 Apalachia Hydroelectric Project — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100001460 Hiwassee Hydroelectric Project — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83001839 Campbell, John C., Folk School Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84000074 Cobb, John Franklin, House — status unmatched, held: no defensible footprint: nearest candidate 153.9m score 0.0
- 84001979 Harshaw Chapel and Cemetery — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
