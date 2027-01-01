# Otero County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-otero-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 19 · sculpt scripts: 15 · packages built: 15 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 19, "finished": 0, "held": 15, "queued": 0, "unmatched": 4, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [04000363](04000363/README.md) | Santa Fe Railway Manzanola Depot | Manzanola | `804ea775-4afa-4aaa-8f74-3c1e3667f627` | held | HELD | 2.9 |
| [07001305](07001305/README.md) | Adobe Stables, Arkansas Valley Fairgrounds | Rocky Ford | `b8ac2a35-840d-49cb-9242-54ca37b36fd7` | held | HELD | 2.7 |
| [07001394](07001394/README.md) | Rocky Ford Post Office | Rocky Ford | `9dd27a5c-78c0-43cc-86af-c180bf807cbb` | held | HELD | 2.7 |
| [100011069](100011069/README.md) | Manzanola United Methodist Church (MUMC) | Manzanola | `2d6783ac-1640-4029-b569-ffabbede4e6f` | held | HELD | 3.0 |
| [100011578](100011578/README.md) | Swink School | Swink | `e15f262f-266b-4f89-a223-3e0628046df4` | held | HELD | 3.0 |
| [100011789](100011789/README.md) | United Methodist Church of La Junta | La Junta | `0e9a4fa6-f54f-4107-bf82-87341a350815` | held | HELD | 2.3 |
| [76000565](76000565/README.md) | U.S. Post Office | La Junta | `dfc0cba0-7460-4827-a1ea-32b24ae0b23d` | held | HELD | 2.7 |
| [78000874](78000874/README.md) | Lincoln School | La Junta | `99b5e7a2-d5ff-4fff-ac04-47e2a05885ba` | held | HELD | 3.0 |
| [79000617](79000617/README.md) | Hart, Wilson A., House | La Junta | `4fecde55-d13d-4d5f-b36b-63346d1c42e3` | held | HELD | 2.9 |
| [83001326](83001326/README.md) | Rourke, Eugene, House | La Junta | `42d24e3c-8744-4006-b078-e5460e2d8bc3` | held | HELD | 3.1 |
| [84000877](84000877/README.md) | Finney, Dr. Frank, House | La Junta | `9d9d8187-2458-4dc8-b56b-85644fb41330` | held | HELD | 2.8 |
| [84000878](84000878/README.md) | Sciumbato, Daniel, Grocery Store | La Junta | `012efd83-a7c9-49be-8d6a-e2a26acb11e6` | held | HELD | 2.3 |
| [92000809](92000809/README.md) | North La Junta School | La Junta | `81d8d2be-f01e-4d65-b3f6-70c91050da24` | held | HELD | 3.2 |
| [95001247](95001247/README.md) | Carnegie Public Library | Rocky Ford | `a100e82d-721c-4fe9-ba3a-8224afd3c643` | held | HELD | 2.5 |
| [96001027](96001027/README.md) | Art Building | Rocky Ford | `76868435-0fe7-46f5-8c40-fb2df15e2f4b` | held | HELD | 2.2 |

## Census refs without a sculpt script yet

- 07000343 La Junta City Park — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100010592 Valley View-Hillcrest Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 66000254 Bent's Old Fort National Historic Site — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80000918 San Juan Avenue Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
