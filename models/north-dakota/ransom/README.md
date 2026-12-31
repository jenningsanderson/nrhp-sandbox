# Ransom County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-ransom-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 8, "finished": 1, "held": 4, "queued": 0, "unmatched": 3, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [05000913](05000913/README.md) | Mizpah Lodge Building | Sheldon | `17164c5a-6037-44c2-8e53-36ea1d18bd85` | held | HELD | 3.1 |
| [79003727](79003727/README.md) | Lisbon Opera House | Lisbon | `cf8151dd-fe88-4dbb-b482-f3a6fce773bd` | held | HELD | 3.3 |
| [85002988](85002988/README.md) | Ransom County Courthouse | Lisbon | `f51a9cad-b065-4a77-9f43-f150b261b96c` | finished | PASS | 3.6 |
| [87001766](87001766/README.md) | Bradford Hotel | Lisbon | `30acd565-a5b4-4ad4-b361-455f22b7c697` | held | HELD | 3.3 |
| [89001749](89001749/README.md) | US Post Office--Lisbon | Lisbon | `10f2bd6b-3419-4558-9e4a-c513aed1dbca` | held | HELD | 3.1 |

## Census refs without a sculpt script yet

- 79001774 Walker, T. J., Historic District — status unmatched, held: district: census only, contributing buildings later (T. J. Walker Historic District)
- 97000184 Lisbon Bridge — status unmatched, held: structure: tier S, never forced into a building footprint (Lisbon Bridge)
- 97000186 Colton's Crossing Bridge — status unmatched, held: structure: tier S, never forced into a building footprint (Colton's Crossing Bridge)
