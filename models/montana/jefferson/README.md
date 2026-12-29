# Jefferson County, Montana — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `montana-jefferson-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 7, "finished": 6, "held": 1, "queued": 0, "publishableRefs": 6}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100007197](100007197/README.md) | Hall Bungalow | Boulder | `011fe79d-1edc-457e-a769-bbbc407a0521` | finished | finished | — |
| [11000951](11000951/README.md) | Modern Hotel | Whitehall | `1d73ca6e-0436-431b-aee1-d4a6937914ff` | finished | finished | — |
| [75001084](75001084/README.md) | Fraternity Hall | Elkhorn | `4872116e-28b0-40b0-9ff9-e69b3c832f15` | finished | finished | — |
| [77000819](77000819/README.md) | Child, W. C., Ranch | East Helena | `ac67d3c9-d6ca-46a4-b1e6-2682474693b3` | finished | finished | — |
| [79001403](79001403/README.md) | Boulder Hot Springs Hotel | Boulder | `9f22a359-8f0a-4d8b-bdfd-435c032e6d83` | finished | finished | — |
| [80002422](80002422/README.md) | Jefferson County Courthouse | Boulder | `20e658ce-fd8c-47de-8507-cbbb09c9b388` | finished | finished | — |

## Census refs without a sculpt script yet

- 85000994  — status held, held: No defensible footprint in latest Overture 2026-12-16.0 1km envelope: nearest 254m/48m2 house vs 70x120ft asylum. Held unmatched census entry, no model file.
