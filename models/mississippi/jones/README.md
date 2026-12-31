# Jones County, Mississippi — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `mississippi-jones-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 11 · sculpt scripts: 8 · census refs without sculpt: 3
- Index counts: `{"entries": 11, "finished": 5, "held": 3, "queued": 0, "unmatched": 3, "publishableRefs": 5}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100001680](100001680/README.md) | Mason, William H. and Marian D., House | Laurel | `0aaa779b-8265-4792-81b4-6cebdd1d75c8` | finished | PASS | 3.6 |
| [100008163](100008163/README.md) | Bynum-Anderson House | Ellisville | `8d2e6803-65cf-4427-bc31-419c609b63e3` | held | HELD | 3.0 |
| [100009007](100009007/README.md) | Lamar Elementary School | Laurel | `bd69658f-4bb1-44b0-89f7-b13a0d5aee8c` | finished | PASS | 3.6 |
| [100011760](100011760/README.md) | Evans House and Barn | Laurel | `30839dd6-48f4-4971-a26c-3ade4b984f06` | held | HELD | 3.0 |
| [84002229](84002229/README.md) | Deason, Amos, House | Ellisville | `58d3bfcc-16b0-4919-b87f-1ba49a290b01` | finished | PASS | 3.8 |
| [87000604](87000604/README.md) | Rogers, Newell, House | Laurel | `4a6fbaa9-b08d-4c74-bc85-5c19e7e7a95d` | held | HELD | 3.2 |
| [94001307](94001307/README.md) | Jones County Courthouse and Confederate Monument at Ellisville | Ellisville | `47c61e8d-c080-42f1-94e4-7d18ed74aa65` | finished | PASS | 3.6 |
| [95001192](95001192/README.md) | New Orleans and Northeastern Railroad Depot | Laurel | `fc626a4a-d8a2-4fb3-95f2-eafa5748d566` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 100005034 Oak Park School Complex — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100005573 Southside Neighborhood Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86001908 Laurel Central Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
