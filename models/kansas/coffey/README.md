# Coffey County, Kansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `kansas-coffey-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 5, "finished": 0, "held": 3, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [87000934](87000934/README.md) | Burlington Carnegie Free Library | Burlington | `6f891a48-723d-4561-b6af-f70137707915` | held | HELD | [{'label': 'Final', 'scores': '3.5/4/3.5/3/2 = 3.2'}] |
| [89001634](89001634/README.md) | US Post Office--Burlington | Burlington | `fbcab630-43fd-4637-a7dd-a97494092461` | held | HELD | [{'label': 'Final', 'scores': '4/3.5/3.5/3.5/2 = 3.4'}] |
| [91001897](91001897/README.md) | Miller, Cleo F., House | Lebo | `5309cf02-da42-4b7e-9ad5-81e6cdb3e20a` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3.5/3/2 = 3.0'}] |

## Census refs without a sculpt script yet

- 05000005 Plaza Theater — status unmatched, held: merged/fragment, coords conflict
- 83000420 Neosho River Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
