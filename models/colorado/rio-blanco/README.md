# Rio Blanco County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-rio-blanco-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 7, "finished": 0, "held": 4, "queued": 0, "unmatched": 3, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [14000060](14000060/README.md) | Meeker I.O.O.F. Lodge--Valentine Lodge No. 47 | Meeker | `e29bab3d-2084-4ec0-ad23-c5691845dc54` | held | HELD | 2.8 |
| [14000421](14000421/README.md) | Coal Creek School | Meeker | `96bb6b24-bba5-45a0-aecb-a5b25bf498af` | held | HELD | 2.8 |
| [78000883](78000883/README.md) | St. James Episcopal Church | Meeker | `0fc021e1-1338-48ff-94be-22df54b28c78` | held | HELD | 2.5 |
| [80000923](80000923/README.md) | Hotel Meeker | Meeker | `9f78b16b-d451-4fd2-b96d-cfa2d66be977` | held | HELD | 2.3 |

## Census refs without a sculpt script yet

- 07001354 Pyramid Guard Station — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100003359 Meeker Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85000233 Hay's Ranch Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
