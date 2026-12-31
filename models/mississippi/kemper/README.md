# Kemper County, Mississippi — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `mississippi-kemper-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 4 · census refs without sculpt: 2
- Index counts: `{"entries": 6, "finished": 1, "held": 3, "queued": 0, "unmatched": 2, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02001497](02001497/README.md) | Zion Baptist Church | Collinsville | `1f8f0e2c-9c3e-48ba-ac25-821cb47aa919` | finished | PASS | 3.8 |
| [06000195](06000195/README.md) | Porterville General Store | Porterville | `76bb7ffb-f3d0-4222-9d2b-8f9422aeb808` | held | HELD | 3.1 |
| [100012731](100012731/README.md) | Kemper County Hospital, (Old) | DeKalb | `f6a0fbb6-f20d-4e27-9f5f-80701621bd78` | held | HELD | 2.8 |
| [85003439](85003439/README.md) | Oliver House | Moscow | `52bdb34c-1033-4034-8d23-57eb5a9a7f40` | held | HELD | 3.3 |

## Census refs without a sculpt script yet

- 16000283 Perkins House — status unmatched, held: nomination coords 32.765688,-88.561280 have no footprint; nearest candidates ambiguous (Perkins House, moved)
- 94000643 Perkins House — status unmatched, held: moved 2012, removed and re-listed as 16000283; superseded record, no model
