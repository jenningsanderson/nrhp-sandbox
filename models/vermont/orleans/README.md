# Orleans County, Vermont — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `vermont-orleans-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 28 · sculpt scripts: 20 · packages built: 20 · package failures: 0 · census refs without sculpt: 8
- Index counts: `{"entries": 28, "finished": 4, "held": 16, "queued": 0, "unmatched": 8, "publishableRefs": 4}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000062](00000062/README.md) | Lakeview Inn | Greensboro | `b343e168-1e20-4657-98da-da7cc51351a9` | held | HELD | 3.3 |
| [00000831](00000831/README.md) | House at 68 Highland Avenue | Newport | `1d17c4a1-5020-4c84-b920-2322073ea138` | held | HELD | 3.3 |
| [01000732](01000732/README.md) | Dickerman, Jerry E., House | Newport | `63893fe7-483d-4a44-b200-65d4a695322d` | held | HELD | 3.3 |
| [01000825](01000825/README.md) | District Number Four School | Craftsbury | `8e2a5448-e7d4-433b-aafc-a04dc57c30f8` | held | HELD | 3.5 |
| [02000663](02000663/README.md) | King Block | Barton | `a40db55e-e6be-448b-8a8d-1a67ca1474e3` | finished | PASS | 3.5 |
| [100012409](100012409/README.md) | John Woodruff Simpson Memorial Library | Craftsbury | `013b90f8-b882-4cb8-8458-642a2d479b54` | held | HELD | 3.0 |
| [11000516](11000516/README.md) | White, Ai J., Duplex | Newport | `72777151-e41a-4d3f-a341-111d9cf4a905` | held | HELD | 3.2 |
| [14000608](14000608/README.md) | U.S. Inspection Station--Beebe Plain, Vermont | Derby | `b21743c9-5772-460c-99f9-43cb1e5cb784` | finished | HELD | 3.6 |
| [14000610](14000610/README.md) | U.S. Inspection Station--North Troy, Vermont | Troy | `360cf45b-1085-4f98-a6cd-5d27babfc572` | held | HELD | 3.2 |
| [75000144](75000144/README.md) | Greensboro Depot | Greensboro Bend | `12dbcd27-0854-4ffc-ae76-a297d5140f9c` | held | HELD | 3.2 |
| [76000143](76000143/README.md) | Haskell Free Library and Opera House | Derby Line | `5073c16d-8364-4bc7-bb3e-ebc28501c64d` | held | HELD | 3.4 |
| [76000144](76000144/README.md) | U.S. Courthouse, Post Office and Customs House | Newport | `2484e438-3aca-471d-b4d6-202a3bff0584` | finished | HELD | 3.6 |
| [78000238](78000238/README.md) | Hayden, William, House | Albany | `f730401b-6bdc-43fb-a231-a85d320cc015` | held | HELD | 3.2 |
| [83004228](83004228/README.md) | Goodrich Memorial Library | Newport | `bb82330e-bd26-438b-8b9b-824eb486228d` | held | HELD | 3.4 |
| [84000336](84000336/README.md) | Orleans County Courthouse and Jail Complex | Newport | `a42260e9-7bc6-4a09-aa5f-0fa087087070` | held | HELD | 3.1 |
| [86003411](86003411/README.md) | Holland Congregational Church | Holland | `8dbf6ab5-60d9-4649-a7a7-319825a71603` | finished | PASS | 3.5 |
| [92000993](92000993/README.md) | Sweeney, J. S., Store, Barn, Livery and Hall | Charleston | `1158864e-1e72-4db9-9b8f-ce50b22049ec` | held | HELD | 3.1 |
| [94001334](94001334/README.md) | Irasburg Town Hall | Irasburg | `c20ba5fe-f28c-44b4-a92b-15aeb2f84409` | held | HELD | 3.3 |
| [98001150](98001150/README.md) | Derby House Hotel | Derby | `91b2f048-f26e-4801-9ae2-7f6d4892aadf` | held | HELD | 3.2 |
| [98001151](98001151/README.md) | Jenne, L.P., Block | Derby | `f0e0ae6e-9d4e-4ca2-b771-afeaed844e13` | held | HELD | 3.1 |

## Census refs without a sculpt script yet

- 05000949 Crystal Lake State Park — status unmatched, held: site: Crystal Lake State Park; contributing park buildings not individually matched, never forced into one footprint
- 06000898 Newport Downtown Historic District — status unmatched, held: district: Newport Downtown Historic District, 121 contributing buildings; district-contributing models later, not forced into one footprint
- 14000609 U.S. Inspection Station--Derby Line, Vermont — status unmatched, held: building extant (84 Main St, Derby Line) but no defensible footprint among candidates: nearest are Derby Line Village Hall, First Universalist Parish and Irving station; unnamed efbfd92e is too small (193 m2) for the documented 7x3-bay 2-story station plus porte-cochere
- 73000197 Brownington Village Historic District — status unmatched, held: district: Brownington Village Historic District, 5 contributing buildings; not forced into one footprint
- 74000249 River Road Covered Bridge — status unmatched, held: structure: covered bridge, tier S, never forced into a building footprint
- 74000328 Orne Covered Bridge — status unmatched, held: structure: covered bridge, tier S, never forced into a building footprint
- 84003468 Fox Hall — status unmatched, held: NRHP point (44.8636,-72.0687) is ~10 km north of Fox Hall Ln off Peene Hill Rd (44.7734,-72.0734); all supplied candidates cluster at the wrong point, none is the gambrel mansion with twin corner towers in the photos
- 94000699 Crystal Lake Falls Historic District — status unmatched, held: district: Crystal Lake Falls Historic District, 41 contributing buildings; not forced into one footprint
