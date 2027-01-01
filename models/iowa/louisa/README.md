# Louisa County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-louisa-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 8, "finished": 0, "held": 6, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000912](01000912/README.md) | Commercial Hotel | Wapello | `4cbc4528-dfb3-42d0-a272-a23973107f26` | held | HELD | — |
| [100009486](100009486/README.md) | Fairview Church and Cemetery | Wapello | `2458138d-c2af-4a21-91ee-0b7c4b23a4d9` | held | HELD | — |
| [100010863](100010863/README.md) | Mellinger Memorial Library | Morning Sun | `ad9a30c5-841a-498e-bfc6-991349a63c63` | held | HELD | 3.1 |
| [73000735](73000735/README.md) | Columbus Junction School 1882-1920 | Columbus Junction | `9056178e-d617-4ef7-828b-f3865fe72fd2` | held | HELD | 3.2 |
| [79003698](79003698/README.md) | Bethel Church | Morning Star | `f8898182-88d5-48ec-9ee5-7378990eedd3` | held | HELD | 3.0 |
| [81000253](81000253/README.md) | Louisa County Courthouse | Wapello | `1a9c9b29-6462-464f-8995-39ac4def314b` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

- 98000512 Gipple's Quarry Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 98000513 County Line Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
