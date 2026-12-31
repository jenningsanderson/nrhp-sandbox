# Bradley County, Arkansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `arkansas-bradley-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 16 · sculpt scripts: 11 · census refs without sculpt: 5
- Index counts: `{"entries": 16, "finished": 2, "held": 9, "queued": 0, "unmatched": 5, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01001190](01001190/README.md) | Blankinship Motor Company Building | Warren | `36c61c43-5685-46b6-b0be-6baa8a9217f8` | held | HELD | 3.6 |
| [03001454](03001454/README.md) | Mt. Olive Rosenwald School | Mt. Olive | `a2c99739-534e-414d-8a17-9a2d8b4c4d30` | held | PASS | 3.7 |
| [03001460](03001460/README.md) | Warren Post Office | Warren | `ada3cdee-8103-48e8-ab2d-088cb823994e` | held | HELD | 3.1 |
| [07000956](07000956/README.md) | Hermitage City Hall and Jail | Hermitage | `c613ec6c-5988-4cf2-8c40-61be1a822e31` | held | PASS | 4.1 |
| [75000375](75000375/README.md) | Bailey House | Warren | `046601be-2f55-4bbc-b6b5-e31795c7e842` | finished | PASS | 3.5 |
| [76000389](76000389/README.md) | Bradley County Courthouse and Clerk's Office | Warren | `e736c266-c5e9-4e7e-bbbf-d0549049fcb3` | held | HELD | 2.6 |
| [77000244](77000244/README.md) | Warren and Ouachita Valley Railway Station | Warren | `dd692f48-f100-447b-b733-7bea3e9a7fad` | finished | PASS | 3.8 |
| [79000433](79000433/README.md) | Adams-Leslie House | Warren | `cf46cdf4-223a-4b77-b70d-4dee07a6748b` | held | HELD | 2.7 |
| [84000660](84000660/README.md) | Ederington House | Warren | `9f4bccd3-ad27-4cd4-8ded-1233b6f5b55c` | held | HELD | 2.8 |
| [90001948](90001948/README.md) | Martin, Dr. John Wilson, House | Warren | `900d7aae-c880-49ad-b081-68a7b6049e38` | held | HELD | 3.4 |
| [99000224](99000224/README.md) | Davis--Adams House | Warren | `c5959ffd-3a6d-4d06-a723-19df01793d37` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 00000628 New Zion AME Zion Church — status unmatched, held: no defensible footprint: nearest candidate 125.5m score 0.0
- 06000827 Wilson--Martin House — status unmatched, held: no defensible footprint: nearest candidate 28.3m score 11.7
- 06001277 Warren Brick Streets — status unmatched, held: structure: tier S, never forced into a building footprint
- 16000433 Warren Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 98000581 St. Luke's Catholic Church — status unmatched, held: no defensible footprint: nearest candidate 42.5m score 0.0
