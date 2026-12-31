# Lemhi County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-lemhi-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 13 · sculpt scripts: 8 · packages built: 8 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 13, "finished": 2, "held": 6, "queued": 0, "unmatched": 5, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [77000468](77000468/README.md) | Myers, Socrates A., House | Salmon | `e6fc1787-bd95-4337-8536-ab720a519fb8` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/3/3 = 3.4'}, {'label': 'Final', 'scores': '4/3.5/4/3.5/2.5 = 3.50'}] |
| [78001078](78001078/README.md) | Lemhi County Courthouse | Salmon | `6ca9aff3-750e-487b-8821-622cba8aa735` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/3/3 = 2.8'}, {'label': 'Final', 'scores': '3/2.5/3.5/3.5/2.5 = 3.00'}] |
| [78001079](78001079/README.md) | Odd Fellows Hall | Salmon | `71dfe25e-1431-4754-ba1e-14e02317268f` | finished | PASS | 3.6 |
| [78001080](78001080/README.md) | Salmon Odd Fellows Hall | Salmon | `61f885d1-7a58-4a2d-83dd-b723cbce701d` | held | HELD | [{'label': 'Final', 'scores': '2/2/2/3/3 = 2.4'}, {'label': 'Final', 'scores': '3/3/3/3.5/2.5 = 3.00'}] |
| [78001081](78001081/README.md) | Shoup Building | Salmon | `574577a3-63b9-4b33-9bc5-d4dac1f6f0cd` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/3/3 = 2.8'}, {'label': 'Final', 'scores': '3.5/3/3/3.5/2.5 = 3.10'}] |
| [79000801](79000801/README.md) | Episcopal Church of the Redeemer | Salmon | `ccfb0383-30c4-42f1-aa81-260947cec52d` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/3/4 = 3.0'}, {'label': 'Final', 'scores': '3.5/3/3.5/3.5/3.5 = 3.40'}] |
| [82000352](82000352/README.md) | Salmon City Hall and Library | Salmon | `aa0130d9-25c7-4c39-a313-ac5328c5607f` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/3/1 = 2.4'}, {'label': 'Final', 'scores': '3.5/3/3/3.5/1.5 = 2.90'}] |
| [98001350](98001350/README.md) | Lemhi Boarding School Girls Dormitory | Lemhi | `80884531-f9c6-4366-9b05-13cf3b158912` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 66000313 Lemhi Pass — status unmatched, held: site: tier S, never forced into a building footprint
- 72001577 Charcoal Kilns — status unmatched, held: structure: tier S, never forced into a building footprint
- 75000634 Leesburg — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 75000635 First Flag Unfurling Site, Lewis and Clark Trail — status unmatched, held: site: tier S, never forced into a building footprint
- 80001330 Geertson, Lars, House — status unmatched, held: no defensible footprint: nearest candidate 449.4m score 0.0
