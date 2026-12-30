# Lyon County, Nevada — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `nevada-lyon-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 7 · packages built: 7 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 8, "finished": 3, "held": 4, "queued": 0, "unmatched": 1, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03000414](03000414/README.md) | Fernley Community Church | Fernley | `c704b60e-bf3d-4869-8cfc-ddaaae633076` | finished | PASS | [{'label': 'Final', 'scores': '4/3.5/4/4/4.5 = 4.00'}] |
| [05000513](05000513/README.md) | Fernley and Lassen Railway Depot | Fernley | `3312dc24-9e8d-4588-9b6b-217de504a5cd` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3/3/3 = 3.10'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3/3.5/2.5 = 3.20'}] |
| [83001111](83001111/README.md) | I.O.O.F. Building, Mason Valley | Yerington | `6a05f1dc-e02b-4351-bc69-e1cb32db5eee` | held | HELD | [{'label': 'Final', 'scores': '2.5/2/2.5/2.5/2 = 2.30'}, {'label': 'Re-Judge', 'scores': '4/4/3/3.5/2.5 = 3.40'}] |
| [83001112](83001112/README.md) | Lyon County Courthouse | Yerington | `09eed889-f2b3-4b97-b9d6-78513534ae4d` | held | HELD | [{'label': 'Final', 'scores': '3/3.5/2.5/3/2.5 = 2.90'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/2.5 = 3.20'}] |
| [84002075](84002075/README.md) | Yerington Grammar School | Yerington | `c632c753-5147-47f6-bf00-a4fdb8c30f7e` | held | HELD | [{'label': 'Final', 'scores': '3/2/2.5/2.5/2 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/3.5/3/3.5/2.5 = 3.10'}] |
| [90000138](90000138/README.md) | US Post Office--Yerington Main | Yerington | `8067c2a4-eeee-4305-b267-fdaffe74b56e` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3/3/2/2.5 = 2.80'}, {'label': 'Re-Judge', 'scores': '4/4/3.5/4/3 = 3.70'}] |
| [97001546](97001546/README.md) | Buckland Station | Stagecoach | `5e2b543f-ce39-4f48-a018-a90d9b4bcf55` | finished | PASS | [{'label': 'Final', 'scores': '4/3.5/3.5/3.5/4 = 3.70'}] |

## Census refs without a sculpt script yet

- 66000456 Fort Churchill — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
