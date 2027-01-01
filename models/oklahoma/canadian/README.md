# Canadian County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-canadian-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 24 · sculpt scripts: 18 · census refs without sculpt: 6
- Index counts: `{"entries": 24, "finished": 4, "held": 14, "queued": 0, "unmatched": 6, "publishableRefs": 4}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000178](00000178/README.md) | El Reno Municipal Swimming Pool Bath House | El Reno | `2c33466b-ebcf-45ce-b215-4bc2436baa32` | held | HELD | 3.3 |
| [00000179](00000179/README.md) | El Reno High School | El Reno | `ed57561c-1d5f-4771-861b-c03f1bcacd4f` | finished | PASS | 3.6 |
| [04000131](04000131/README.md) | Avant's Cities Service Station | El Reno | `35f13ed2-664c-4888-b204-3435fe20a7aa` | held | HELD | 3.3 |
| [04000132](04000132/README.md) | Jackson Conoco Service Station | El Reno | `d7d0a93e-0bc8-41d1-b4a6-8cbe959f2473` | held | HELD | 3.3 |
| [08000852](08000852/README.md) | Lassen, Henry, House | El Reno | `781089f3-8b08-4df9-a431-945f9f21c428` | held | HELD | 3.4 |
| [100010406](100010406/README.md) | St. John's Evangelical Lutheran Church | Okarche | `66d396f9-62d1-4df1-9160-554da7f1bcaf` | held | HELD | 3.3 |
| [14000592](14000592/README.md) | Meloy House | Mustang | `818e062e-877b-453e-8d61-25c68b7b6017` | held | HELD | 3.4 |
| [75001560](75001560/README.md) | Red Cross Canteen | El Reno | `f9fe664b-916d-4097-aedd-8011e76a1318` | held | HELD | 3.2 |
| [78002220](78002220/README.md) | Southern Hotel | El Reno | `856354ca-1855-4573-9331-bb5d8c8a237c` | finished | PASS | 3.5 |
| [79001988](79001988/README.md) | El Reno Hotel | El Reno | `a03127b8-17d4-4352-bc3b-7a5405ecfcd1` | held | HELD | 3.1 |
| [80003257](80003257/README.md) | Carnegie Library | El Reno | `3a86e1cb-8a38-489e-b7a0-57e6a3367082` | held | HELD | 3.4 |
| [80003258](80003258/README.md) | Czech Hall | Yukon | `9379561f-6c01-44e9-b467-e95601a1d2af` | finished | PASS | 3.5 |
| [82003670](82003670/README.md) | Mulvey Mercantile | Yukon | `45d44de6-3dd9-4eaa-94d1-b78ffcb4d7ed` | held | HELD | 3.2 |
| [83002078](83002078/README.md) | Rock Island Depot | El Reno | `be67217b-9960-4fd3-b0ed-b0eb60ebe1c7` | held | HELD | 3.3 |
| [83002079](83002079/README.md) | West Point Christian Church | Yukon | `010283bc-a5a2-4336-a403-d1e73f59ad36` | finished | PASS | 3.6 |
| [84002977](84002977/README.md) | Yukon Public Library | Yukon | `f5c709b3-dee6-4b1d-ae18-686d5d1e879b` | held | HELD | 3.4 |
| [85002790](85002790/README.md) | Canadian County Jail | El Reno | `9d320647-7546-4908-96f4-e448f93b99ac` | held | HELD | 3.3 |
| [88001317](88001317/README.md) | Goff, William I. and Magdalen M., House | El Reno | `5647141f-f3b7-4961-bc9f-df82eaf742d5` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

- 03001239 Bridgeport Hill Service Station — status unmatched, held: no defensible footprint: nearest candidate 6.7m score 33.3
- 04000129 Bridgeport Hill--Hydro OK 66 Segment — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 70000529 Fort Reno — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 73001557 Darlington Agency Site — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79001989 Mennoville Mennonite Church — status unmatched, held: no candidate footprint within 300m of NRHP point
- 83004164 Richardson Building — status unmatched, held: no candidate footprint within 300m of NRHP point
