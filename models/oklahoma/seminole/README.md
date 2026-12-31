# Seminole County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-seminole-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 18 · sculpt scripts: 11 · census refs without sculpt: 7
- Index counts: `{"entries": 18, "finished": 0, "held": 11, "queued": 0, "unmatched": 7, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03000880](03000880/README.md) | Strother Memorial Chapel | Seminole | `ebd2f598-1aa5-4101-a8bf-8d592286e36a` | held | HELD | 3.1 |
| [100007546](100007546/README.md) | Seminole High School | Seminole | `98bd2204-5de2-4cdb-97ed-2ff50eef3b17` | held | HELD | 2.0 |
| [100011957](100011957/README.md) | Van-Sanford Apartments | Seminole | `f09ca443-e15c-4421-b7a4-ddf374b9b85d` | held | HELD | 2.4 |
| [15000580](15000580/README.md) | Seminole Municipal Building | Seminole | `f10b85dc-d4cb-4d5d-8dc5-a2464f9c6a58` | held | HELD | 3.0 |
| [75001573](75001573/README.md) | Grisso, W. E., Mansion | Seminole | `e4bebe61-7223-4e90-b344-d8cde1ae856f` | held | HELD | 2.9 |
| [80003299](80003299/README.md) | Brown, Jackson, House | Wewoka | `400deb7c-9974-4866-8fec-588591e39b6f` | held | HELD | 3.2 |
| [84003429](84003429/README.md) | Seminole County Courthouse | Wewoka | `eeab38fb-47fe-420e-98ee-2216dfd8f172` | held | HELD | 2.9 |
| [85001744](85001744/README.md) | Johnson, J. Coody, Building | Wewoka | `57bacac5-bf3d-41f1-b309-36878af027f6` | held | HELD | 2.7 |
| [86001083](86001083/README.md) | Hotel Aldridge | Wenoka | `f4d6c6f4-b198-4f9c-9a3a-b6a4a1b85e18` | held | HELD | 2.7 |
| [86001094](86001094/README.md) | Home Stake Oil and Gas Company Building | Seminole | `5b1911b4-876d-4b4c-ac5e-998803a29b55` | held | HELD | 3.2 |
| [94000483](94000483/README.md) | Konawa Armory | Konawa | `f43a98f3-9fcc-416d-a1c4-29193d1f6f74` | held | HELD | 2.8 |

## Census refs without a sculpt script yet

- 74001668 Mekasukey Academy — status unmatched, held: site: tier S, never forced into a building footprint
- 81000468 Seminole Whipping Tree — status unmatched, held: site: tier S, never forced into a building footprint
- 82003701 Brown, Alice, House — status unmatched, held: no defensible footprint: nearest candidate 39.8m score 0.2
- 84003427 Rosenwald Hall — status unmatched, held: no defensible footprint: nearest candidate 200.8m score 0.0
- 85001697 Brown, Silas L., House — status unmatched, held: no defensible footprint: nearest candidate 31.8m score 8.2
- 85001698 Sinclair Loading Rack — status unmatched, held: structure: tier S, never forced into a building footprint
- 85002475 Wewoka Switch and Side Tracks — status unmatched, held: structure: tier S, never forced into a building footprint
