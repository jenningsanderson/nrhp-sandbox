# Bonner County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-bonner-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 18 · sculpt scripts: 14 · packages built: 14 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 18, "finished": 6, "held": 8, "queued": 0, "unmatched": 4, "publishableRefs": 6}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000566](01000566/README.md) | Olson, Charles A. and Mary, House | Sandpoint | `650cd21c-7f12-4cb5-b69e-1ee373b35046` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/3/4 = 3.0'}, {'label': 'Final', 'scores': '3/3/3/3/4 = 3.2'}] |
| [01000836](01000836/README.md) | Sandpoint Federal Building | Sandpoint | `fb0da7af-47bb-4d6a-ae7d-27c4bdaf6341` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/4 = 3.0'}, {'label': 'Final', 'scores': '3/3/2/3/4 = 3.0'}] |
| [100004821](100004821/README.md) | Co-op Gas & Supply Company | Sandpoint | `4dbecc1b-17d5-4b5f-b678-6678f731770b` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.0'}, {'label': 'Final', 'scores': '4/3/3/3/3 = 3.2'}] |
| [73000682](73000682/README.md) | Sandpoint Burlington Northern Railway Station | Sandpoint | `f33cf9d4-8052-4f4a-9d62-b7dd7af9688f` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/4/4 = 3.6'}] |
| [82002507](82002507/README.md) | Vinther and Nelson Cabin | Coolin | `0d9e3343-0d31-44f5-a837-71955eef51e5` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/4 = 3.4'}, {'label': 'Final', 'scores': '3/3/4/4/4 = 3.6'}] |
| [82002508](82002508/README.md) | Nesbitt, Amanda, House | Sandpoint | `0ee6fb90-9ba7-4f71-9702-2cda532b8b60` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/4 = 3.4'}, {'label': 'Final', 'scores': '4/3/3/3/4 = 3.4'}] |
| [83000282](83000282/README.md) | Bernd, W. A., Building | Sandpoint | `be7a2274-bb40-4a79-84a6-5e7167ba172d` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/3/2 = 2.6'}, {'label': 'Final', 'scores': '3/2/3/3/2 = 2.6'}] |
| [86002148](86002148/README.md) | Sandpoint Community Hall | Sandpoint | `14f75cb6-f833-4103-b4ce-54d0b1e75646` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/4/3 = 3.5'}] |
| [86002153](86002153/README.md) | Dover Church | Dover | `048dc495-2420-4939-930c-05db5e765ef3` | held | held | — |
| [91001718](91001718/README.md) | Hotel Charbonneau | Priest River | `9ac1f805-bdd2-4c49-b9bd-657a9ae532ed` | finished | PASS | 3.5 |
| [95001402](95001402/README.md) | Priest River High School | Priest River | `98566d52-b733-4b9c-a4f3-352763415fe6` | held | HELD | [{'label': 'Final', 'scores': '3/3.5/3/3.5/3 = 3.2'}] |
| [99000418](99000418/README.md) | Settlement School | Priest River | `32457f92-c52b-4507-92c7-819adbda69ad` | held | held | — |
| [99001277](99001277/README.md) | Sandpoint High School | Sandpoint | `38faea7b-3343-4744-bdf8-ddb2444a435d` | finished | PASS | 3.9 |
| [99001418](99001418/README.md) | Lamb Creek School | Priest River | `6e6d627e-abd1-4169-81ce-fa4bce2cc656` | finished | PASS | 3.5 |

## Census refs without a sculpt script yet

- 84001100 Sandpoint Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94000661 Priest River Experimental Forest — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94001450 Lake Pend Oreille Lime and Cement Industry Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 95001057 Priest River Commercial Core Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
