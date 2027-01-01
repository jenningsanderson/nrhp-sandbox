# Kit Carson County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-kit-carson-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 4 · census refs without sculpt: 3
- Index counts: `{"entries": 7, "finished": 0, "held": 4, "queued": 0, "unmatched": 3, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [07001149](07001149/README.md) | Hudson, Sim, Motor Company | Burlington | `b669bc6a-44fa-40ec-83fd-c4dfd03d3d2a` | held | HELD | 2.6 |
| [07001249](07001249/README.md) | Burlington Gymnasium | Burlington | `a81c1c58-d6ac-4471-b91b-ad912ac2ffca` | held | HELD | 2.7 |
| [84000859](84000859/README.md) | Burlington State Armory | Burlington | `5a4a3604-91bd-42b7-aaea-c6c2dd2a9029` | held | HELD | 3.3 |
| [86001123](86001123/README.md) | Winegar Building | Burlington | `174c8e98-d239-468e-8d98-d7ed62962447` | held | HELD | 3.3 |

## Census refs without a sculpt script yet

- 02001143 Spring Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 78000861 Elitch Gardens Carousel — status unmatched, held: object: tier S, never forced into a building footprint
- 90001421 Flagler Hospital — status unmatched, held: no defensible footprint: nearest candidate 28.8m score 11.2
