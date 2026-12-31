# Leake County, Mississippi — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `mississippi-leake-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 2 · census refs without sculpt: 2
- Index counts: `{"entries": 4, "finished": 1, "held": 1, "queued": 0, "unmatched": 2, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [82000576](82000576/README.md) | Jordan House | Carthage | `ca0e0c51-f135-4a14-9eef-16f5c3206f1a` | held | HELD | 2.8 |
| [83000956](83000956/README.md) | U.S. Post Office | Carthage | `1dc04cc0-ba8c-4bae-bbd4-28837733d318` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 12000432 Carthage Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 76000158 Robinson Road (190-191-3M) — status unmatched, held: structure: tier S, never forced into a building footprint
