# Rio Grande County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-rio-grande-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 13 · sculpt scripts: 7 · census refs without sculpt: 6
- Index counts: `{"entries": 13, "finished": 0, "held": 7, "queued": 0, "unmatched": 6, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03001011](03001011/README.md) | First Methodist Episcopal Church | Monte Vista | `aecde948-e500-422d-b18c-e12c1a4b45aa` | held | HELD | 3.2 |
| [08001009](08001009/README.md) | Spruce Lodge | South Fork | `ddb2a60e-5d8b-4d6e-b3d3-8d5b6a00faee` | held | HELD | 2.8 |
| [86000182](86000182/README.md) | US Post Office and Federal Building--Monte Vista Main | Monte Vista | `d6a13774-9721-469f-acfc-8bfa05934577` | held | HELD | 3.1 |
| [90000870](90000870/README.md) | El Monte Hotel | Monte Vista | `7d2aa6f8-e8c8-4527-a5e0-85a4652a6576` | held | HELD | 2.6 |
| [95000439](95000439/README.md) | Carnegie Library | Monte Vista | `a89b9b63-2e7b-4188-bb03-f57518ae0d98` | held | HELD | 2.7 |
| [95000782](95000782/README.md) | Monte Vista Library | Monte Vista | `ec79cfdf-0aaa-4830-9803-13aa9188f3be` | held | HELD | 3.3 |
| [96000274](96000274/README.md) | Central School Auditorium and Gymnasium | Monte Vista | `7fd698e0-c525-4f19-ba48-727560d7a8e9` | held | HELD | 2.7 |

## Census refs without a sculpt script yet

- 02001132 Denver & Rio Grande Railroad South Fork Water Tank — status unmatched, held: structure: tier S, never forced into a building footprint
- 02001408 Creede Branch, Denver and Rio Grande Railroad — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85000234 Sutherland Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 85000235 Wheeler Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 91001612 Monte Vista Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 98000437 Keck Homestead — status unmatched, held: no defensible footprint: nearest candidate 299.9m score 30.0
