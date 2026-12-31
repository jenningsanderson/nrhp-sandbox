# Jasper County, Mississippi — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `mississippi-jasper-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 1 · census refs without sculpt: 2
- Index counts: `{"entries": 3, "finished": 1, "held": 0, "queued": 0, "unmatched": 2, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03000388](03000388/README.md) | Montrose Presbyterian Church | Montrose | `a531c3bf-bb3f-47b4-afb8-2dcce11a8b27` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 08000265 Graham House — status unmatched, held: no defensible footprint (Graham House, 43x38.7 ft Greek Revival cottage; candidates do not match form)
- 94000147 Jasper County Jail, Old — status unmatched, held: no defensible footprint (Old Jasper County Jail; roof almost gone 1993, identity uncertain)
