# O Brien County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-o_brien-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 2 · packages built: 1 · package failures: 1 · census refs without sculpt: 0
- Index counts: `{"entries": 2, "finished": 1, "held": 1, "queued": 0, "unmatched": 0, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [77001504](77001504/README.md) | Carnegie Library | Sheldon | `5c2ac0b1-90dd-4277-ae99-9c3746cf2adc` | held | HELD | 3.2 |
| [81000656](81000656/README.md) | O'Brien County Courthouse | Primghar | `09bb00e9-0bc4-4d38-9e44-91dc3f1108a5` | finished | PASS (package failed) | 3.5 |

## Package build failures (honest, ship/iterate)

- 81000656: sculpt.py does not build rounds/stage-3.gltf, the last saved round; save the final model as the last round, or fix sculpt.py
