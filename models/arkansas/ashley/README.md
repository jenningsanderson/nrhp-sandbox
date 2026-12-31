# Ashley County, Arkansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `arkansas-ashley-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 28 · sculpt scripts: 19 · census refs without sculpt: 9
- Index counts: `{"entries": 28, "finished": 2, "held": 17, "queued": 0, "unmatched": 9, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02001673](02001673/README.md) | Crossett Post Office | Crossett | `9263ee62-eb61-4927-a527-182844c7a16f` | held | HELD | 3.2 |
| [06001285](06001285/README.md) | Parkdale Baptist Church--AS0051 | Parkdale | `4d179ee4-2b3d-4fb8-be37-12c83601cce9` | held | HELD | 3.0 |
| [07000505](07000505/README.md) | Parkdale Methodist Church | Parkdale | `5edba0ea-c871-42ea-8440-9696142c15c0` | finished | PASS | 3.6 |
| [07000966](07000966/README.md) | Crossett Municipal Building | Crossett | `dc713823-b032-49a7-90de-312991b42cfe` | held | HELD | 2.4 |
| [10000018](10000018/README.md) | Crossett Methodist Church | Crossett | `bae02bc6-d7ef-45d3-88f3-f612a3e4f00e` | held | HELD | 2.6 |
| [100009337](100009337/README.md) | Crossett, Edward C., Youth Center | Crossett | `38b8f2de-4780-46bb-b89d-0cc72b7549aa` | held | HELD | 2.6 |
| [100009391](100009391/README.md) | Ashley County Courthouse | Hamburg | `e920c694-ca3d-45ac-ae89-c768ffdcdd81` | held | HELD | 2.4 |
| [75000373](75000373/README.md) | Watson-Sawyer House | Hamburg | `29ff3357-2ef9-41a3-9ef1-9c8545b06d58` | held | HELD | 3.2 |
| [77000242](77000242/README.md) | Watson House | Hamburg | `d1f2862c-d262-449d-8292-27eb9397f52c` | finished | PASS | 3.6 |
| [82000797](82000797/README.md) | Dean House | Portland | `c1c528c8-9117-404f-8456-9271f46023a1` | held | HELD | 3.0 |
| [82000798](82000798/README.md) | Pugh House | Portland | `db6fb59e-61c4-4b42-9fdb-fa9a7f7510ac` | held | HELD | 3.0 |
| [84000002](84000002/README.md) | Williams, Dr. Robert George, House | Parkdale | `84ddfb96-5e78-47d8-b4cd-a87377eeb256` | held | HELD | 3.4 |
| [91000589](91000589/README.md) | Hamburg Presbyterian Church | Hamburg | `172da090-bab3-444b-b542-a54fd60de7a0` | held | HELD | 3.4 |
| [92000388](92000388/README.md) | First United Methodist Church | Hamburg | `1acd2fff-b0de-4390-8426-48e2d8054585` | held | HELD | 2.8 |
| [92000957](92000957/README.md) | Naff House | Portland | `38812df1-2968-400d-9945-e771ff03811f` | held | HELD | 2.8 |
| [93001085](93001085/README.md) | Crossett Experimental Forest Building No. 6 | Crossett | `a9bd0c7c-09f1-4692-b49d-5f29b799c03d` | held | HELD | 3.0 |
| [93001086](93001086/README.md) | Crossett Experimental Forest Building No. 8 | Crossett | `8f7bcc29-406c-497d-af03-63303b0273b1` | held | HELD | 3.0 |
| [95001141](95001141/README.md) | Fisher, John P., House | Portland | `3006f177-1e50-499c-b540-6cab7fa2f90b` | held | PASS | 3.6 |
| [96000310](96000310/README.md) | Hawkins, Dr. M. C., House | Parkdale | `379ed337-89d0-4fb2-bbe2-e21efc36526c` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

- 06000078 Crossroads Fire Tower — status unmatched, held: structure: tier S, never forced into a building footprint
- 06000087 Sumner--White Dipping Vat — status unmatched, held: structure: tier S, never forced into a building footprint
- 06000942 Portland United Methodist Church — status unmatched, held: no defensible footprint: nearest candidate 34.1m score 5.9
- 07000965 Crossett Municipal Auditorium — status unmatched, held: no defensible footprint: nearest candidate 35.0m score 5.0
- 08001333 Hamburg Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100001003 Bethel Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 11000684 Hamburg Cemetery Historic Section — status unmatched, held: site: tier S, never forced into a building footprint
- 93001084 Crossett Experimental Forest Building No. 2 — status unmatched, held: no defensible footprint: nearest candidate 101.2m score 0.0
- 94000189 Bunckley, W. R., House — status unmatched, held: no candidate footprint within 300m of NRHP point
