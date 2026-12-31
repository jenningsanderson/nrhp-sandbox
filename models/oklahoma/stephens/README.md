# Stephens County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-stephens-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 10 · sculpt scripts: 9 · census refs without sculpt: 1
- Index counts: `{"entries": 10, "finished": 4, "held": 5, "queued": 0, "unmatched": 1, "publishableRefs": 4}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00001039](00001039/README.md) | Brittain--Garvin House | Duncan | `2ac03aeb-1267-426e-823c-5a7aeedfe1c9` | held | HELD | 3.4 |
| [01000207](01000207/README.md) | Simmons, Louis B., House | Duncan | `cec1775e-cd2f-4490-80f3-3e7bdda3b0e0` | held | HELD | 3.2 |
| [03000512](03000512/README.md) | Foreman, W.T., House | Duncan | `4c282114-4829-4fed-968b-1d313aa7683b` | finished | PASS | 3.6 |
| [86001098](86001098/README.md) | Johnson Hotel and Boarding House | Duncan | `2ca08cd3-b49b-43f4-84b3-6d47d8df38e4` | finished | PASS | 3.7 |
| [93000677](93000677/README.md) | Chrislip, H. C., House | Duncan | `60ea70d4-8e57-4547-af70-49e01d3b4aec` | held | HELD | 2.9 |
| [94000282](94000282/README.md) | Marlow Armory | Marlow | `e0fa3bc7-bd0c-407b-bd6f-68fa574419e3` | finished | PASS | 3.7 |
| [95001417](95001417/README.md) | Patterson Hospital | Duncan | `d4472b84-ec3d-49a1-ad30-e074b0f444fd` | held | HELD | 2.8 |
| [96001490](96001490/README.md) | Duncan Armory | Duncan | `e5bf57f5-ca1f-48a6-8a8b-edd0e48a91e3` | held | HELD | 3.2 |
| [99001427](99001427/README.md) | Duncan Public Library | Duncan | `127fde7b-abb1-4bff-930c-28ae23d2f94a` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 83002128 Montgomery-Linam House — status unmatched, held: no defensible footprint: nearest candidate 12.9m score 27.1
