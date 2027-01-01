# Keokuk County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-keokuk-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 10 · sculpt scripts: 7 · packages built: 7 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 10, "finished": 2, "held": 5, "queued": 0, "unmatched": 3, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [73000733](73000733/README.md) | Masonic Opera House | What Cheer | `8c8d152b-cad8-4783-8d0e-20849cedad99` | finished | HELD | 3.5 |
| [81000251](81000251/README.md) | Keokuk County Courthouse | Sigourney | `f26e3858-8576-4bd0-96b9-d3125070156d` | held | HELD | 3.2 |
| [83000381](83000381/README.md) | Sigourney Public Library | Sigourney | `4743f650-e7f8-4154-941c-af7678bb447c` | held | HELD | 3.3 |
| [84000010](84000010/README.md) | Lancaster School | Sigourney | `545c89c4-546e-49af-b90e-d2b32d69cfa9` | finished | PASS | 3.7 |
| [86002277](86002277/README.md) | Saints Peter and Paul Roman Catholic Church | Harper | `3d61c47e-1c36-4b35-bfa2-f884cb8d42b2` | held | HELD | 3.3 |
| [90001195](90001195/README.md) | Hayesville Independent School | Hayesville | `811556cb-0598-4b5e-b3f1-4629e1a6656f` | held | HELD | 2.9 |
| [97001608](97001608/README.md) | Singmaster, C.F. and Mary, House | Keota | `8394db4f-5add-4e8e-8949-e26c671068cb` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 82002626 Bruce Goldfish Fisheries — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 83000382 White, Theodore, House — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 99000487 Public Square Historic District — status unmatched, held: district: census only, contributing buildings not individually matched this run
