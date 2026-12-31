# Pike County, Arkansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `arkansas-pike-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 9 · sculpt scripts: 4 · census refs without sculpt: 5
- Index counts: `{"entries": 9, "finished": 1, "held": 3, "queued": 0, "unmatched": 5, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000609](00000609/README.md) | Jones General Store and Esso Station | Langley | `cc7bb907-be43-4ecd-9dd5-93f7d5d26344` | held | HELD | 3.0 |
| [03000400](03000400/README.md) | Murfreesboro Cities Service Station | Murfreesboro | `5cee674a-aa74-4a72-a915-a2af683eff1e` | held | PASS | 3.6 |
| [86002863](86002863/README.md) | Pike County Courthouse | Murfreesboro | `6f7524c8-84e9-48be-9c9b-7549bbeb5d0e` | held | HELD | 3.4 |
| [90001381](90001381/README.md) | Rosenwald School | Delight | `f8cd92b2-2728-4ade-9cc4-22693cbbd00e` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 00000635 Self Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 05001079 Shelton--Lockeby House — status unmatched, held: no defensible footprint: nearest candidate 213.0m score 0.0
- 73000386 Crater Of Diamonds State Park — status unmatched, held: site: tier S, never forced into a building footprint
- 86000384 Conway Hotel — status unmatched, held: no defensible footprint: nearest candidate 226.3m score 0.0
- 96000692 Glenwood Iron Mountain Railroad Depot — status unmatched, held: no defensible footprint: nearest candidate 66.7m score 0.0
