# Payette County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-payette-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 15 · sculpt scripts: 13 · packages built: 13 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 15, "finished": 3, "held": 10, "queued": 0, "unmatched": 2, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [10000159](10000159/README.md) | Portia Club | Payette | `3ba42107-96f1-4bb4-a6d4-4b3c90bdc4da` | held | HELD | [{'label': 'Final', 'scores': '4/3.5/3.5/3.5/2 = 3.30'}, {'label': 'Final', 'scores': '4/4/3.5/3.5/2 = 3.40'}] |
| [78001092](78001092/README.md) | Coughanour Apartment Block | Payette | `15a44418-3a2d-4dd3-a510-ad6a84a760a4` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3/3.5/3 = 3.30'}, {'label': 'Final', 'scores': '3.5/4/3.5/3/3 = 3.40'}] |
| [78001093](78001093/README.md) | Moss, A. B., Building | Payette | `ddb71276-6a17-42b4-88ef-78ab5f9e6a15` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [78001094](78001094/README.md) | St. James Episcopal Church | Payette | `86e886f7-d619-4076-9976-df35d91f0e0d` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/2.5/3.5/2.5 = 3.10'}, {'label': 'Final', 'scores': '4/3.5/3.5/3.5/2.5 = 3.40'}] |
| [78001095](78001095/README.md) | Whitney, Grant, House | Payette | `e6be0223-debc-4fa7-affc-64c85eb4e2e2` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3/3.5/2 = 3.10'}, {'label': 'Final', 'scores': '3.5/4/3.5/3.5/2 = 3.30'}] |
| [78001096](78001096/README.md) | Woodward Building | Payette | `0daae745-82af-47f2-a337-c047266fc8dd` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [79000808](79000808/README.md) | Payette City Hall and Courthouse | Payette | `c56bb198-9eb7-4681-90d4-ad3550f8202b` | held | HELD | [{'label': 'Final', 'scores': '3/3/3.5/3.5/3 = 3.20'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3 = 3.40'}] |
| [82000358](82000358/README.md) | Jacobsen, N. A., Building | Payette | `e3936eef-bfab-4727-9012-4098273777ae` | held | HELD | [{'label': 'Final', 'scores': '3/3/2.5/3/3 = 2.90'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3 = 3.40'}] |
| [82000359](82000359/README.md) | New Plymouth Congregational Church | New Plymouth | `885d5381-d3dc-4e14-8980-af395735ebde` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/4 = 3.60'}] |
| [82000360](82000360/README.md) | Palumbo, J. C., Fruit Company Packing Warehouse Building | Payette | `6382ad17-4ee5-422a-85f1-011822289df3` | finished | PASS | 3.9 |
| [89000134](89000134/README.md) | US Post Office--Payette Main | Payette | `54779b78-4aa4-4ab4-a64d-99686ff31894` | finished | PASS | 3.5 |
| [91001892](91001892/README.md) | McCall District Administrative Site | McCall | `df4e9729-ca2c-4281-a9ea-7df50834df9d` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/2 = 3.0'}, {'label': 'Final', 'scores': '3/3/3/3/2 = 2.8'}] |
| [97001610](97001610/README.md) | Jacobsen, N.A., House | Payette | `55d410b1-e918-4cb3-81ae-6768440a72fe` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.2'}, {'label': 'Final', 'scores': '3/3/3/3/4 = 3.2'}] |

## Census refs without a sculpt script yet

- 13000353 St. John's Church — status unmatched, held: no defensible footprint: nearest candidate 481.5m score 0.0
- 78001091 Chase, David C., House — status unmatched, held: no defensible footprint: nearest candidate 28.5m score 11.5
