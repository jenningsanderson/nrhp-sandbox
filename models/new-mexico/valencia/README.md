# Valencia County, New-Mexico — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-mexico-valencia-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 18 · sculpt scripts: 11 · packages built: 11 · package failures: 0 · census refs without sculpt: 7
- Index counts: `{"entries": 18, "finished": 2, "held": 9, "queued": 0, "unmatched": 7, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03000051](03000051/README.md) | Otero's 66 Service | Los Lunas | `e50c6a77-af73-43c4-934a-f8ba78028ab1` | held | HELD | [{'label': 'Final', 'scores': '2/2/2/3/3 = 2.40'}, {'label': 'Re-Judge', 'scores': '3.5/3/3/3.5/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3 = 3.40'}] |
| [100003676](100003676/README.md) | Belen City Hall | Belen | `c8bfacd7-4f9d-4182-a6c9-77970125245e` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.5/2/3/2.5 = 2.50'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/2.5 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [70000417](70000417/README.md) | San Estevan del Rey Mission Church | Acoma | `4d61e6ea-12c5-4ee7-bfb4-79e308a15fe9` | held | HELD | [{'label': 'Final', 'scores': '2.5/3/2.5/3.5/3 = 2.90'}, {'label': 'Re-Judge', 'scores': '3/2.5/2.5/3/3 = 2.80'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/3 = 3.30'}] |
| [73001155](73001155/README.md) | San Jose de la Laguna Mission and Convento | Laguna Pueblo | `9cdcf129-3e74-4198-a751-9dc676024da3` | held | HELD | [{'label': 'Final', 'scores': '1.5/2/2/2/2 = 1.90'}, {'label': 'Re-Judge', 'scores': '3/3/3/3.5/2.5 = 3.00'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [75001175](75001175/README.md) | Luna, Tranquilino, House | Los Lunas | `ee3e87f8-9bd7-482b-a15b-0bc12e622a6e` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.5/2.5/3/2.5 = 2.60'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/2.5 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/4/3.5/2.5 = 3.40'}] |
| [77000932](77000932/README.md) | Tome Jail | Tome | `aecfc933-85e5-48ab-8474-e778145a2a0d` | finished | PASS | [{'label': 'Final', 'scores': '3/2.5/2.5/3.5/3.5 = 3.00'}, {'label': 'Re-Judge', 'scores': '3.5/2.5/3/3.5/3.5 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [78001835](78001835/README.md) | Baca, Miguel E., House | Adelino | `c17c4b69-092e-476a-97aa-1b045bb93515` | held | HELD | [{'label': 'Final', 'scores': '3/2.5/2.5/3/2.5 = 2.70'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/2.5 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [79001562](79001562/README.md) | Atchison, Topeka, and Santa Fe Railroad Depot | Los Lunas | `8b7b6094-cb6e-4ce5-ab7d-071a805f54b5` | finished | PASS | [{'label': 'Final', 'scores': '3.5/2/2.5/2.5/3.5 = 2.80'}, {'label': 'Re-Judge', 'scores': '3.5/2.5/3/3.5/3.5 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [80002574](80002574/README.md) | Belen Hotel | Belen | `214cc4e7-023a-4120-921e-92778f5cc82f` | held | HELD | [{'label': 'Final', 'scores': '2/2.5/2/2/3 = 2.30'}, {'label': 'Re-Judge', 'scores': '3.5/3/3/3.5/2.5 = 3.10'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [83004180](83004180/README.md) | Harvey, Belen, House | Belen | `5b2dc6ec-d85d-4559-b4ea-269b2d8e1d09` | held | HELD | [{'label': 'Final', 'scores': '1.5/2/2/3/2 = 2.10'}, {'label': 'Re-Judge', 'scores': '3/3/3.5/3.5/2.5 = 3.10'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [87000131](87000131/README.md) | Wittwer, Dr. William Frederick, House | Los Lunas | `810ee57b-90ab-42b1-9848-ed80a58258e3` | held | HELD | [{'label': 'Final', 'scores': '1.5/2/2/2.5/2 = 2.00'}, {'label': 'Re-Judge', 'scores': '3.5/2.5/3/3/2 = 2.80'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2 = 3.20'}] |

## Census refs without a sculpt script yet

- 66000043 El Morro National Monument — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000500 Acoma — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000502 Hawikuh — status unmatched, held: site: tier S, never forced into a building footprint
- 73001154 Laguna Pueblo — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80002575 Chaves, Felipe, House — status unmatched, held: queued rematch: nearest 230.3m score0
- 80002576 Village of Encinal Day School — status unmatched, held: queued rematch: nearest 36.7m score3.3 below threshold no evidence; rematch
- 96000739 El Cerro Tome Site — status unmatched, held: site: tier S, never forced into a building footprint
