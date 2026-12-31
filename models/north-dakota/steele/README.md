# Steele County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-steele-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 3, "finished": 2, "held": 0, "queued": 0, "unmatched": 1, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [75001306](75001306/README.md) | Baldwin's Arcade | Hope | `25e4cc19-58b7-4516-85c9-391d40c008a8` | finished | PASS | 3.9 |
| [85002995](85002995/README.md) | Steele County Courthouse | Finley | `13bcf34d-28d5-40ff-b8d2-6cd6dad4d8e4` | finished | PASS | 4.1 |

## Census refs without a sculpt script yet

- 97000183 Beaver Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint (pinned Pratt pony truss bridge, c.47ft)
