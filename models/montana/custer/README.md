# Custer County, Montana — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `montana-custer-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 13 · sculpt scripts: 12 · packages built: 12 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 13, "finished": 12, "held": 1, "queued": 0, "publishableRefs": 12}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03000923](03000923/README.md) | Snell, Walrond and Elizabeth, House | Miles City | `c8dd9bcb-eedd-44d8-a5a1-7311a16fbec8` | finished | unjudged-legacy | — |
| [03001299](03001299/README.md) | Shore, Thomas and Beulah, House | Miles City | `8284c81f-307b-4778-929b-dc14030a3113` | finished | unjudged-legacy | — |
| [08001324](08001324/README.md) | Holy Rosary Hospital | Miles City | `e881bd00-1ae2-4124-b1b0-27e984a16b16` | finished | unjudged-legacy | — |
| [10000132](10000132/README.md) | Northern Pacific Railway Depot | Miles City | `92530787-4804-40d3-bfa2-a495ebb65e4f` | finished | unjudged-legacy | — |
| [79001400](79001400/README.md) | Miles City Steam Laundry | Miles City | `b6f6eeda-9aff-4874-978e-bcfb60709ef3` | finished | unjudged-legacy | — |
| [79003723](79003723/README.md) | Miles City Waterworks Building and Pumping Plant Park | Miles City | `6856713d-5838-496b-ab6d-bb81f55fbe12` | finished | unjudged-legacy | — |
| [82003161](82003161/README.md) | Miles, George M., House | Miles City | `ff57ad19-f061-49ef-a8d2-b0f7d4d2e5b1` | finished | unjudged-legacy | — |
| [86000686](86000686/README.md) | US Post Office--Miles City Main | Miles City | `aca5bd77-a45d-41cc-8bfc-b007fe6356e7` | finished | unjudged-legacy | — |
| [86002747](86002747/README.md) | Harmon, William, House | Miles City | `24106a59-efa8-4091-8935-49df67520916` | finished | unjudged-legacy | — |
| [88001117](88001117/README.md) | Olive Hotel | Miles City | `a0c740d2-3723-410d-9f59-0dc1e5181cf9` | finished | unjudged-legacy | — |
| [88001118](88001118/README.md) | Mountain States Telephone and Telegraph Company | Miles City | `654d4c20-353d-4846-b774-3192c7cb02d5` | finished | unjudged-legacy | — |
| [92000115](92000115/README.md) | Ursuline Convent of the Sacred Heart | Miles City | `e0a5521c-d3fe-4a8e-a72b-77213ce6666b` | finished | unjudged-legacy | — |

## Census refs without a sculpt script yet

- 97000501  — status held, held: No defensible footprint in latest Overture 2026-12-16.0: jail is 20ft2in x 12ft (22.5m2); smallest candidate within 250m is 39.8m2 and Ismay Jail place point (167m from NRHP point) has no building within 39.9m (nearest e087ac6e 136.3m2 house-scale, f15adae2 contains 20 Jail House Drive 221.8m2). Tiny jail missing from Overture/ML. Held unmatched census entry, no model file.
