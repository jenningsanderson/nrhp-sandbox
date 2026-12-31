# Gooding County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-gooding-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 13 · sculpt scripts: 10 · packages built: 10 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 13, "finished": 7, "held": 3, "queued": 0, "unmatched": 3, "publishableRefs": 7}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03001367](03001367/README.md) | Schubert Theatre | Gooding | `d4f7c0fc-5bd5-45c4-9f80-af688d1cc152` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
| [78001062](78001062/README.md) | Roberts, Morris, Store | Hagerman | `28cc82bf-2a45-4461-adbb-8389c7d7547f` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/4/1 = 3.20'}] |
| [80001328](80001328/README.md) | Citizens State Bank | Gooding | `0c9b961d-36ba-408b-82d2-7cc02a3b9ded` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/4/2 = 3.20'}] |
| [82000348](82000348/README.md) | Thompson Mortuary Chapel | Gooding | `eab669fb-58d0-49d4-9615-50fddf99a435` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/4/2 = 3.20'}] |
| [82000349](82000349/README.md) | Trinity Episcopal Church | Gooding | `fb998c78-5a70-49ec-a497-e2e4e32c5a72` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/4/3 = 3.60'}] |
| [82000350](82000350/README.md) | West Point Grade School | Wendell | `e02dad71-5cb5-456d-86a8-e7f32bc3ec34` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/4 = 4.00'}] |
| [83000286](83000286/README.md) | Gooding College Campus | Gooding | `eae93942-da02-45ed-9b77-04be2898a87f` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/4 = 3.80'}] |
| [85002155](85002155/README.md) | Kelly's Hotel | Gooding | `39d25079-047b-4200-91bb-672edf6dc5a2` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/4/3 = 3.60'}] |
| [89001000](89001000/README.md) | Hagerman State Bank, Limited | Hagerman | `53e25c80-7531-4374-81cd-ed50cf8536ed` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/4/3 = 3.40'}, {'label': 'Final', 'scores': '3/4/4/4/3 = 3.60'}] |
| [92001412](92001412/README.md) | Mays, James Henry and Ida Owen, House | Wendell | `5b69a634-9d4f-4e1e-825d-5ee11668557a` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 75000631 Priestly's Hydraulic Ram — status unmatched, held: structure: tier S, never forced into a building footprint
- 84001132 Teater, Archie, Studio — status unmatched, held: no defensible footprint: nearest candidate 37.5m score 2.5
- 98001172 Owsley Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
