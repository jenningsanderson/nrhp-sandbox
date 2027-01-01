# Garfield County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-garfield-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 35 · sculpt scripts: 25 · census refs without sculpt: 10
- Index counts: `{"entries": 35, "finished": 12, "held": 13, "queued": 0, "unmatched": 10, "publishableRefs": 12}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100001073](100001073/README.md) | Harrison School | Enid | `eb043424-bcc6-463d-b06b-1061b66d26bc` | finished | PASS | 3.6 |
| [100001589](100001589/README.md) | Babe's Package Store | Enid | `b47e9ae7-6cfc-4bd8-87d2-e98c98c5503c` | finished | PASS | 3.5 |
| [100001590](100001590/README.md) | Briggs, Eugene S., Auditorium | Enid | `b0cf9054-2363-437a-98fe-25cbd8beb601` | finished | PASS | 3.6 |
| [100001591](100001591/README.md) | Security National Bank | Enid | `8ee4dbcd-dfd4-40a2-bf7c-43f5b315f90d` | held | HELD | 2.8 |
| [100002216](100002216/README.md) | Enid High School Observatory | Enid | `630bbd1e-2684-4d4c-b23a-81915881d6f5` | held | HELD | 2.7 |
| [100007233](100007233/README.md) | Liberty Federal Savings and Loan Association Building | Enid | `8926fe80-df58-400c-a489-896ef4daf095` | held | HELD | 2.9 |
| [100009399](100009399/README.md) | Bank of Drummond | Drummond | `a6461281-b5c4-4b9b-9976-9e94aa735e7c` | held | HELD | 2.6 |
| [100010777](100010777/README.md) | Booker T. Washington School | Enid | `a1c834a1-a35d-4bdf-a791-e31bc2255ea3` | held | HELD | 3.2 |
| [12000346](12000346/README.md) | Clay Hall | Enid | `98d01f0c-efdd-4345-bca1-73a09d620cac` | finished | PASS | 3.5 |
| [13000939](13000939/README.md) | Cherokee Terrace Apartments | Enid | `0d8b44fb-421e-49f3-8974-a519cf2a04c3` | held | HELD | 3.4 |
| [15000867](15000867/README.md) | Fuksa, John and Mary, Farm | Bison | `9e98f309-5184-4d0f-860a-fcbf1e73e815` | finished | PASS | 3.6 |
| [15000868](15000868/README.md) | Marshall Hall | Enid | `845a9835-b90c-4cb5-b1d6-944f37a76819` | finished | PASS | 3.5 |
| [15000869](15000869/README.md) | Public Library of Enid and Garfield County | Enid | `86b0aedc-8ae7-40cf-a1ae-12073b4f3de1` | finished | PASS | 3.5 |
| [16000370](16000370/README.md) | Carrier Congregational Church | Carrier | `9bdea85a-7f80-47f7-ae8c-8c5773fa8249` | finished | PASS | 3.6 |
| [79003639](79003639/README.md) | Rock Island Depot | Enid | `bbe2e2b1-629a-47a8-b21d-4b4934bccf8c` | held | HELD | 3.1 |
| [84003018](84003018/README.md) | Garfield County Courthouse | Enid | `425c8793-29ad-4f87-86bf-e324719c2e21` | finished | PASS | 3.6 |
| [84003021](84003021/README.md) | Kimmell Barn | Covington | `20d0d859-a838-4b95-9462-cf87a13e8465` | held | HELD | 3.3 |
| [85002789](85002789/README.md) | Broadway Tower | Enid | `915f1b4b-6aa6-48ad-81f4-e2e9f48ec508` | finished | PASS | 3.5 |
| [85003339](85003339/README.md) | Kaufman, H. L., House | Enid | `5824ddaa-a639-48fd-b4fe-93564b43c673` | held | HELD | 3.5 |
| [87000417](87000417/README.md) | Eason, T. T., Mansion | Enid | `5c3b032b-060f-42f7-b4b6-8a4097f9c21e` | finished | PASS | 3.5 |
| [87000418](87000418/README.md) | McCristy--Knox Mansion | Enid | `49776f09-25c2-4405-b9d5-0eb820325f3b` | finished | PASS | 3.7 |
| [88001370](88001370/README.md) | Enid Armory | Enid | `6a360656-98a4-4265-b7b5-7ff28e5ab67d` | held | HELD | 2.8 |
| [89000848](89000848/README.md) | Jackson School | Enid | `972ed5ce-4e3e-4619-a095-c01c8657dea1` | held | HELD | 3.4 |
| [92001833](92001833/README.md) | Champlin, H. H., House | Enid | `3127152e-8bb5-4121-9fea-b84c4cfb05d5` | held | HELD | 3.4 |
| [97000613](97000613/README.md) | Lamerton House | Enid | `dae2cca5-3239-472f-b470-9fa3372373be` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 04001328 Kenwood Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 06001110 Waverley Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 07001265 Enid Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 09000239 Enid Terminal Grain Elevators Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100010778 Covington Jail — status unmatched, held: no defensible footprint: nearest candidate 10.2m score 29.8
- 15000870 Kisner, Robert R. and Minnie L., House — status unmatched, held: no candidate footprint within 300m of NRHP point
- 15000871 Santa Fe Freight Depot — status unmatched, held: no candidate footprint within 300m of NRHP point
- 84003014 Bank of Hunter — status unmatched, held: no defensible footprint: nearest candidate 24.6m score 15.4
- 86002357 Hoy, R. E., No. 1 Oil Well — status unmatched, held: site: tier S, never forced into a building footprint
- 96000305 Enid Cemetery and Calvary Catholic Cemetery — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
