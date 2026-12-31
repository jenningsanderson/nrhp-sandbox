# Boundary County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-boundary-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 8, "finished": 4, "held": 2, "queued": 0, "unmatched": 2, "publishableRefs": 4}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [14000252](14000252/README.md) | U.S. Inspection Station--Porthill, Idaho | Porthill | `26c6bebe-4c4c-4791-b40f-6d73331fea4d` | finished | PASS | 3.6 |
| [84001104](84001104/README.md) | Fry's Trading Post | Bonners Ferry | `2b5390e7-8762-41d4-9228-96d754b1f3c9` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.8'}, {'label': 'Final', 'scores': '3.5/3/3.5/3.5/2.5 = 3.20'}] |
| [87001581](87001581/README.md) | Boundary County Courthouse | Bonners Ferry | `9152b732-e8b7-4ecd-95f7-c5d0e38438e1` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/3/3 = 3.6'}] |
| [89000129](89000129/README.md) | US Post Office--Bonners Ferry Main | Bonners Ferry | `3294f1a1-2ddf-4208-ab44-f8272728c63a` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/3 = 3.8'}] |
| [92000417](92000417/README.md) | North Side School | Bonners Ferry | `6300c4f4-1f46-4602-8277-d8468f1c73d8` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.6'}] |
| [97001650](97001650/README.md) | Soderling, Russell and Pearl, House | Bonners Ferry | `44c41335-1d5a-4bc9-8c38-7ef0217cfdab` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.8'}, {'label': 'Final', 'scores': '3.5/3/3.5/3.5/2 = 3.10'}] |

## Census refs without a sculpt script yet

- 83000283 Snyder Guard Station Historical District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94000630 Spokane & International Railroad Construction Camp — status unmatched, held: site: tier S, never forced into a building footprint
