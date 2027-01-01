# Cherokee County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-cherokee-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 20 · sculpt scripts: 13 · census refs without sculpt: 7
- Index counts: `{"entries": 20, "finished": 4, "held": 9, "queued": 0, "unmatched": 7, "publishableRefs": 4}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03000516](03000516/README.md) | Tahlequah Carnegie Library | Tahlequah | `a24de419-75b8-4d76-851b-616925a19525` | held | HELD | 3.3 |
| [05001002](05001002/README.md) | Alston--Bedwell House | Tahlequah | `897bdf3c-985c-4ecc-8c72-3a527efcce7f` | held | HELD | 3.4 |
| [05001165](05001165/README.md) | Logan, Leonard M., House | Tahlequah | `1c6c49a1-7c4f-426a-a3a7-637b7fa2c6b6` | finished | PASS | 3.5 |
| [06000791](06000791/README.md) | Franklin, M.E., House | Tahlequah | `ed7737c4-12ae-4698-bbdd-70b885bba529` | held | HELD | 3.4 |
| [06000793](06000793/README.md) | Rosamund | Tahlequah | `9b6d2f94-615e-479f-8c08-1fca7bf66b3e` | finished | PASS | 3.5 |
| [06000798](06000798/README.md) | American Legion Hut | Oklahoma | `8a950e00-5396-4b00-8fe7-b99aa5a0ea9d` | finished | PASS | 3.6 |
| [10000621](10000621/README.md) | American Baptist Home Mission House | Tahlequah | `2c0d0c91-e838-432a-b765-eff52cf51ef5` | held | HELD | 3.2 |
| [74001656](74001656/README.md) | Cherokee National Jail | Tahlequah | `77c01aa3-ff82-4e4d-8a69-a2cb47133fe9` | held | HELD | 3.4 |
| [74001657](74001657/README.md) | Cherokee Supreme Court Building | Tahlequah | `29a42ccb-8a57-4062-b50e-8922f5dbd5e8` | held | HELD | 3.1 |
| [76001557](76001557/README.md) | Indian University of Tahlequah | Tahlequah | `07aabf10-b873-4216-9db3-1817f668aa37` | held | HELD | 3.4 |
| [85000618](85000618/README.md) | French-Parks House | Tahlequah | `fccfaef8-57fe-4a65-8b4b-95cc952b6af1` | held | HELD | 3.5 |
| [93000155](93000155/README.md) | Thompson, Joseph M., House | Tahlequah | `540c329c-330d-4fda-b9c6-c1b7b034284b` | held | HELD | 3.4 |
| [94000488](94000488/README.md) | Tahlequah Armory | Tahlequah | `76e62496-0292-456c-9614-561ccb5a3498` | finished | PASS | 3.5 |

## Census refs without a sculpt script yet

- 02000170 Ross Cemetery — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 04001330 Illinois Campground — status unmatched, held: site: tier S, never forced into a building footprint
- 06001113 Park Hill Mission Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 70000530 Murrell Home — status unmatched, held: no defensible footprint: nearest candidate 279.9m score 0.0
- 73001558 Cherokee Female Seminary — status unmatched, held: no defensible footprint: nearest candidate 19.7m score 20.3
- 74001658 First Cherokee Female Seminary Site — status unmatched, held: site: tier S, never forced into a building footprint
- 78002221 Loeser, Dr. Irwin D., Log Cabin — status unmatched, held: no defensible footprint: nearest candidate 27.4m score 12.6
