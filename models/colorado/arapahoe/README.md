# Arapahoe County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-arapahoe-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 26 · sculpt scripts: 20 · census refs without sculpt: 6
- Index counts: `{"entries": 26, "finished": 0, "held": 20, "queued": 0, "unmatched": 6, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [04001111](04001111/README.md) | Knight--Wood House | Littleton | `1d239cbc-4de9-45c2-a09a-d9781fd45969` | held | HELD | 3.2 |
| [07000340](07000340/README.md) | Commandant of Cadets Building, US Air Force Academy | Aurora | `b2f71d15-3926-42e4-8946-2439e79e1b63` | held | HELD | 2.9 |
| [100000928](100000928/README.md) | Jamaica Primary School | Aurora | `ae3893fd-3b94-462d-8128-252e1b93771d` | held | HELD | 2.9 |
| [100003671](100003671/README.md) | Littleton Post Office | Littleton | `7a805ae9-f814-4236-af4d-0d8b368c381e` | held | HELD | 2.7 |
| [100006716](100006716/README.md) | Englewood I.O.O.F. Lodge No. 138 Building | Englewood | `85f7e273-5ad4-4673-8c02-ee157cd63d9c` | held | HELD | 1.9 |
| [11000465](11000465/README.md) | Englewood Post Office | Englewood | `22d41ccc-384c-486e-bf35-13bf7f832a5f` | held | HELD | 3.2 |
| [16000447](16000447/README.md) | Key Savings and Loan Association Building | Englewood | `6767a674-fd96-4946-be62-8d6c7122bd83` | held | HELD | 2.6 |
| [80000875](80000875/README.md) | Brown, David W., House | Englewood | `9af27a91-3a91-4138-9709-e97abcbeba9c` | held | HELD | 3.0 |
| [80000876](80000876/README.md) | Littleton Town Hall | Littleton | `ef660b3e-65ba-4e1f-a721-42c88e9ad416` | held | HELD | 2.1 |
| [83003501](83003501/README.md) | Seventeen Mile House | Parker | `889ce0b4-b83a-406c-84e9-2d6f5fa68ee5` | held | HELD | 2.7 |
| [84000790](84000790/README.md) | Melvin School | Aurora | `2a5e8634-7984-44a3-b7f3-ae319eca8cce` | held | HELD | 3.3 |
| [85002565](85002565/README.md) | Smith, William, House | Aurora | `7dbd1069-812a-4447-987f-9fbc0e9f7744` | held | HELD | 2.8 |
| [86000022](86000022/README.md) | Gully Homestead | Aurora | `d33cf1d0-7056-4afd-95fe-33e3b194da9d` | held | HELD | 3.4 |
| [89000010](89000010/README.md) | DeLaney Barn | Aurora | `8220aad3-52f1-4eff-9da2-477719175d85` | held | HELD | 3.6 |
| [92000808](92000808/README.md) | Curtis School | Greenwood Village | `57fef4dd-7ed1-472e-867c-f76c5254a2a4` | held | HELD | 1.5 |
| [98000294](98000294/README.md) | Foster--Buell Estate | Cherry Hills Village | `825f06bb-0671-4bc9-a1d6-54c484ce8e34` | held | HELD | 3.0 |
| [98000610](98000610/README.md) | Little Estate | Cherry Hills Village | `86116c86-6457-4fb8-8826-e6d377fc3d5b` | held | HELD | 2.8 |
| [98001130](98001130/README.md) | Maitland Estate | Cherry Hills Village | `ede815bb-7842-4ad0-bf94-12bf77b550f1` | held | HELD | 2.2 |
| [98001635](98001635/README.md) | Geneva Home | Littleton | `899c1616-73f3-41f5-8395-2f4536f17704` | held | HELD | 2.4 |
| [99001143](99001143/README.md) | Owen Estate | Cherry Hills Village | `e1b96ca2-d80d-48e5-b99e-ec88a3972e8e` | held | HELD | 2.9 |

## Census refs without a sculpt script yet

- 07000341 Hopkins Farm — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100012015 South Dahlia Lane — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 12000550 Arapaho Hills — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 70000152 Comanche Crossing of the Kansas Pacific Railroad — status unmatched, held: site: tier S, never forced into a building footprint
- 98000291 Littleton Main Street — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 98001249 Arapahoe Acres — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
