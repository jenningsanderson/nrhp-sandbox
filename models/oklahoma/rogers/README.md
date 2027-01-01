# Rogers County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-rogers-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 19 · sculpt scripts: 12 · census refs without sculpt: 7
- Index counts: `{"entries": 19, "finished": 2, "held": 10, "queued": 0, "unmatched": 7, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03000876](03000876/README.md) | Verdigris Club Lodge | Catoosa | `57e00d9c-c157-48c6-b6f4-c04c6f22c248` | finished | PASS | 3.6 |
| [04000525](04000525/README.md) | Chelsea Motel | Chelsea | `ccfdfc2c-3d45-42c4-93a2-8849230d3622` | finished | PASS | 3.5 |
| [100009400](100009400/README.md) | Will Rogers Memorial Library | Claremore | `c0bc6dba-3cc2-424b-90bf-1ac056867079` | held | HELD | 3.2 |
| [15000875](15000875/README.md) | Foyil Filling Station | Claremore | `2b2296af-dc0c-481f-a4c6-a4b2c35c7757` | held | HELD | 3.2 |
| [82003696](82003696/README.md) | Belvidere, The | Claremore | `eaf7ed74-c653-40b8-80b6-bb43854256ef` | held | HELD | 3.2 |
| [82003697](82003697/README.md) | Eastern University Preparatory School | Claremore | `fdeb58ef-833a-48fb-aec3-e1ed256c9cd6` | held | HELD | 3.4 |
| [82003698](82003698/README.md) | Meyer, Maurice, Barracks | Claremore | `7a43d8ee-c69c-41dc-94ca-e9e5afbe63bf` | held | HELD | 3.4 |
| [82003699](82003699/README.md) | Oologah Bank | Oologah | `bcf780d0-72d1-4177-876b-2ac049030466` | held | HELD | 3.2 |
| [83002127](83002127/README.md) | Mendenhall's Bath House | Claremore | `23f9a9e6-b67d-4002-85b2-55885b55b96e` | held | HELD | 3.4 |
| [94001508](94001508/README.md) | Rogers, Will, Hotel | Claremore | `32972b47-3dad-4ca7-9583-7f068e4a0f42` | held | HELD | 3.5 |
| [95000042](95000042/README.md) | Claremore Auto Dealership | Claremore | `0c037bf7-6fab-4c3a-9b1a-fbc824868f57` | held | HELD | 3.4 |
| [99001086](99001086/README.md) | Beck, I.W.W., Building | Oologah | `ea0c86ae-c68f-48a2-92e8-f07520f57e10` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

- 06000796 Pryor Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 16000623 Downtown Claremore Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 70000538 Rogers, Will, Birthplace — status unmatched, held: no candidate footprint within 300m of NRHP point
- 82001498 Hogue House — status unmatched, held: no defensible footprint: nearest candidate 25.1m score 14.9
- 82001499 Oologah Pump — status unmatched, held: site: tier S, never forced into a building footprint
- 82003700 Hanes Home — status unmatched, held: no defensible footprint: nearest candidate 217.1m score 0.0
- 99000354 Ed Galloway's Totem Pole Park — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
