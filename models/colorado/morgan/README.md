# Morgan County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-morgan-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 15 · sculpt scripts: 12 · census refs without sculpt: 3
- Index counts: `{"entries": 15, "finished": 2, "held": 10, "queued": 0, "unmatched": 3, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01001194](01001194/README.md) | Central Platoon School | Brush | `dd26808e-5c3d-406b-81cb-e5adf29e6d4c` | held | HELD | 2.9 |
| [02000289](02000289/README.md) | Morgan County Courthouse and Jail | Fort Morgan | `e5ca559e-6b8a-48d0-bed9-8d7c8772d6ce` | held | HELD | 2.8 |
| [04000337](04000337/README.md) | Trail School, Old | Wiggins | `9a689212-281a-4967-a4a1-2ff7fe5d24d0` | finished | PASS | 3.5 |
| [04000596](04000596/README.md) | Fort Morgan State Armory | Fort Morgan | `8b98d15b-3e51-4b2e-9659-f67354e97788` | held | HELD | 3.2 |
| [05001161](05001161/README.md) | German Evangelical Immanuel Congregational Church | Brush | `89b30937-43ed-44a5-bab8-0c6c5db48157` | finished | PASS | 3.5 |
| [07000696](07000696/README.md) | Rankin Presbyterian Church | Brush | `0f52048f-ce10-4f12-ad4e-c1cfd6b62fa4` | held | HELD | 2.7 |
| [10000216](10000216/README.md) | Lincoln School | Fort Morgan | `8b2fd7f8-a669-456a-9821-29fc5fb99dc7` | held | HELD | 3.5 |
| [82002310](82002310/README.md) | All Saints Church of Eben Ezer | Brush | `8b5f44ca-fd1e-4423-ab01-e4d4bc8240f6` | held | HELD | 2.7 |
| [86000177](86000177/README.md) | US Post Office--Fort Morgan Main | Fort Morgan | `fa8eb54a-f17e-44c4-9e34-b76e094bbd2f` | held | HELD | 3.3 |
| [90001422](90001422/README.md) | Farmers State Bank Building | Fort Morgan | `dab5b95f-30ae-4cba-b08d-3affaa2a8219` | held | HELD | 2.6 |
| [95001339](95001339/README.md) | Fort Morgan City Hall | Fort Morgan | `199dc83d-af84-463c-803a-32ce2612591e` | held | HELD | 2.9 |
| [97000017](97000017/README.md) | Knearl School | Brush | `e4983e59-045b-418c-9cf0-bc0d26a52004` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 85000221 Rainbow Arch Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 87001286 Sherman Street Historic Residential District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 93001553 Fort Morgan Power Plant Building — status unmatched, held: structure: tier S, never forced into a building footprint
