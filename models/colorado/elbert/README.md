# Elbert County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-elbert-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 1 · census refs without sculpt: 1
- Index counts: `{"entries": 2, "finished": 0, "held": 1, "queued": 1, "unmatched": 0, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [80000899](80000899/README.md) | St. Mark United Presbyterian Church | Elbert | `a811492e-afee-44b5-8966-9a80378a5051` | held | HELD | 2.7 |

## Census refs without a sculpt script yet

- 100008713 First National Bank of Elizabeth — status queued, held: matched strong candidate, sculpt queued (wave continues); identity/evidence check at sculpt time
