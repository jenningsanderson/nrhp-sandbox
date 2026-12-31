# Greene County, Mississippi — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `mississippi-greene-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 1 · census refs without sculpt: 1
- Index counts: `{"entries": 2, "finished": 1, "held": 0, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02001389](02001389/README.md) | Vernal Presbyterian Church | Lucedale | `15170e82-fc4e-438a-bea9-c7c017e5ade6` | finished | PASS | 3.7 |

## Census refs without a sculpt script yet

- 88002478 Leaf River Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
