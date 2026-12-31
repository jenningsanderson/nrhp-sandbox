# Power County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-power-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 12 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 6
- Index counts: `{"entries": 12, "finished": 2, "held": 4, "queued": 0, "unmatched": 6, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [06000741](06000741/README.md) | Warwas, Richard and Winnie, House | American Falls | `3c55dd14-ee06-42cd-a997-81902e34a8c5` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.8'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2 = 3.20'}] |
| [07000002](07000002/README.md) | Sparks, Walter, House | American Falls | `630410cf-ecad-4907-b67c-2f52aa0d9894` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.8'}, {'label': 'Final', 'scores': '3/3.5/3/3.5/2 = 3.00'}] |
| [07000004](07000004/README.md) | St. John's Episcopal Church | American Falls | `4347df07-3831-4d1c-83de-1a56e3f86ede` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/3/3 = 3.6'}] |
| [08000252](08000252/README.md) | Davie, William, House | American Falls | `fcf96ada-fdf5-4f35-98a2-94ed63a7c869` | finished | PASS | 3.6 |
| [87001601](87001601/README.md) | Power County Courthouse | American Falls | `1d46bdb7-54a9-4919-9f75-4e3c71086d2a` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/4/3 = 3.4'}, {'label': 'Final', 'scores': '3.5/3.5/4/4/2.5 = 3.50'}] |
| [95000507](95000507/README.md) | Bethany Deaconess Hospital | American Falls | `8e2a0f9a-a726-483e-a7f2-77c566a9f43f` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/2 = 3.0'}, {'label': 'Final', 'scores': '3.5/3/3.5/3.5/2 = 3.10'}] |

## Census refs without a sculpt script yet

- 01001480 American Falls Reservoir Flooded Townsite — status unmatched, held: site: tier S, never forced into a building footprint
- 73000688 Oregon Trail Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74002296 Oregon Trail Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 76000680 American Falls East Shore Power Plants — status unmatched, held: no defensible footprint: nearest candidate 353.1m score 0.0
- 78001097 Register Rock — status unmatched, held: object: tier S, never forced into a building footprint
- 93000380 Oneida Milling and Elevator Company Grain Elevator — status unmatched, held: structure: tier S, never forced into a building footprint
