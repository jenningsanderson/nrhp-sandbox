# Logan County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-logan-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 18 · sculpt scripts: 13 · census refs without sculpt: 5
- Index counts: `{"entries": 18, "finished": 6, "held": 7, "queued": 0, "unmatched": 5, "publishableRefs": 6}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100001869](100001869/README.md) | Benedictine Heights Hospital | Guthrie | `8dffbf91-95cb-4580-a4c4-a4468b2c1f0d` | held | HELD | 3.2 |
| [100012781](100012781/README.md) | Melvin B. Tolson House | Langston | `f1e0ee85-4c2c-46bc-8ed8-a15d84d86318` | held | HELD | 2.4 |
| [16000087](16000087/README.md) | Excelsior Library | Guthrie | `28a00ece-1b79-4d60-869b-35f418feff22` | held | HELD | 3.3 |
| [71000666](71000666/README.md) | Carnegie Library | Guthrie | `0d339229-75fc-483c-a037-1b117165fa45` | held | HELD | 3.2 |
| [73001564](73001564/README.md) | Co-Operative Publishing Company Building | Guthrie | `399acef7-dd4b-4b30-a58c-3bed155d0ca0` | finished | PASS | 3.6 |
| [84003141](84003141/README.md) | Logan County Courthouse | Guthrie | `218af512-28c3-4fdb-b987-d328784b3d66` | finished | PASS | 3.6 |
| [84003143](84003143/README.md) | Methodist Church of Marshall | Marshall | `10473c25-a825-4847-9fde-369cb195c0cd` | held | HELD | 3.1 |
| [84003145](84003145/README.md) | Mulhall United Methodist Church | Mulhall | `ab247f31-d5e3-4313-83ba-e9159724bc11` | finished | PASS | 3.6 |
| [84003146](84003146/README.md) | Oklahoma State Bank Building | Mulhall | `807f3f68-566c-4905-a66f-42e4f87b5463` | held | HELD | 3.4 |
| [87000503](87000503/README.md) | Scottish Rite Temple | Guthrie | `c066f92f-f170-40d8-9afe-7d7e2952b65d` | held | HELD | 3.3 |
| [94001082](94001082/README.md) | Morris House | Langston | `eadbc05c-29dc-41f3-8879-54099df6f73b` | finished | PASS | 3.5 |
| [94001083](94001083/README.md) | Guthrie Armory | Guthrie | `c0a25017-0a50-4e91-9247-a2d620cce7a8` | finished | PASS | 3.5 |
| [96000379](96000379/README.md) | Debo, Angie, House | Marshall | `56ed6464-adec-4549-bfdd-62fa3831f450` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 100001074 Ozark Trails--Indian Meridian Obelisk — status unmatched, held: object: tier S, never forced into a building footprint
- 100011493 Langston Jail — status unmatched, held: no defensible footprint: nearest candidate 241.7m score 0.0
- 74001664 Guthrie Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79002000 St. Joseph Convent and Academy — status unmatched, held: no defensible footprint: nearest candidate 214.8m score 0.0
- 98001593 Langston University Cottage Row Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
