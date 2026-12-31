# Greenlee County, Arizona — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `arizona-greenlee-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 10 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 7
- Index counts: `{"entries": 10, "finished": 0, "held": 3, "queued": 0, "unmatched": 7, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [77000236](77000236/README.md) | Potter, Dell, Ranch House | Clifton | `6d87290e-b0c0-4a59-be63-4232eefc09e9` | held | HELD | [{'label': 'Final', 'scores': '2/2/1/3/2 = 2.00'}] |
| [79003445](79003445/README.md) | Clifton Casa Grande Building | Clifton | `141c89e4-4da0-4fcb-8da6-4d07a22edd51` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/4/3 = 3.40'}] |
| [83002998](83002998/README.md) | Billingsley, Benjamin F., House | Duncan | `990b5cf7-865b-433b-8f35-9e3592e7971f` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/4/2 = 3.40'}] |

## Census refs without a sculpt script yet

- 87002452 Bear Mountain Lookout Complex — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001625 Solomonville Road Overpass — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001626 Solomonville Road Overpass — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001627 Black Gap Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001628 Gila River Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001661 Park Avenue Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 90000339 Clifton Townsite Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
