# Griggs County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-griggs-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 4, "finished": 2, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [08000994](08000994/README.md) | Oscar-Zero Missile Alert Facility | Cooperstown | `26a01b3b-541d-453b-934e-cd6d4c96937c` | finished | PASS | 3.6 |
| [77001025](77001025/README.md) | Griggs County Courthouse | Cooperstown | `abfbde35-5014-4196-bc83-37970267850e` | held | HELD | 3.3 |
| [87001775](87001775/README.md) | Northern Lights Masonic Lodge | Cooperstown | `0bf7e449-d85f-43ab-bc33-a000e777d97e` | finished | PASS | 3.5 |

## Census refs without a sculpt script yet

- 97000179 Romness Bridge — status unmatched, held: structure: tier S, never forced into a building footprint (Romness Bridge)
