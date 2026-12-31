# Miller County, Arkansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `arkansas-miller-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 34 · sculpt scripts: 22 · census refs without sculpt: 12
- Index counts: `{"entries": 34, "finished": 0, "held": 22, "queued": 0, "unmatched": 12, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000245](00000245/README.md) | Texarkana US Post Office and Courthouse | Texarkana | `e1ecfe0e-13c2-4a74-b786-5cee76d21a7d` | held | HELD | 2.4 |
| [00000608](00000608/README.md) | Clifton, John, House | Texarkana | `119617fb-09e2-4ecd-9fd6-d47f513e0176` | held | HELD | 2.6 |
| [03001456](03001456/README.md) | Texarkana, Arkansas, Municipal Building | Texarkana | `4039d017-dd73-4adc-870f-6f176e1feca0` | held | HELD | 2.4 |
| [04001508](04001508/README.md) | Ahern, Patrick J., House | Texarkana | `89ca7f2b-63b9-47bf-95d4-d478142a9ed4` | held | HELD | 2.6 |
| [06001313](06001313/README.md) | Mullins Court | Texarkana | `c1db0a68-e52f-4c80-8cdb-e70ad44ec1e7` | held | HELD | 2.8 |
| [08000725](08000725/README.md) | Swift Building | Texarkana | `028abb63-a1ad-4b25-8656-6ec6f3eaf7e8` | held | HELD | 2.0 |
| [08000727](08000727/README.md) | Cotton Belt Railroad Office Building | Texarkana | `77f8ab9d-57b7-4ffd-885c-27f601ec2196` | held | HELD | 2.0 |
| [08000728](08000728/README.md) | Hopkins Feed and Seed Store | Texarkana | `ed7d4893-4617-4d4c-acde-bc3287b6da4c` | held | HELD | 2.6 |
| [100009342](100009342/README.md) | Williams-Arnold-Staley House | Texarcana | `6bdbf770-0435-41c0-b1dc-7b70734710a0` | held | HELD | 2.8 |
| [100011830](100011830/README.md) | Porter-McClure Paint Company Store | Texarkana | `2a202320-a646-4173-95b1-e1fe91170747` | held | HELD | 2.6 |
| [76000433](76000433/README.md) | Dean House | Texarkana | `9ec1c2ad-c5e7-4eb6-8bf3-744c2f943148` | held | HELD | 2.6 |
| [76000434](76000434/README.md) | Orr School | Texarkana | `ee1edfc2-f028-4de7-bc3d-e51e5ebdd7cb` | held | HELD | 2.8 |
| [78000611](78000611/README.md) | Texarkana Union Station | Texarkana | `a8e3f48f-86e4-48e6-858a-3e8c0ef09139` | held | HELD | 2.0 |
| [82002124](82002124/README.md) | Bottoms House | Texarkana | `463c0739-c0e8-4b56-9b38-68914a54679c` | held | HELD | 3.2 |
| [82002126](82002126/README.md) | Garrison, Augustus M. House | Texarkana | `069b7c97-68e2-494f-857c-f72b6d612cbe` | held | HELD | 3.0 |
| [90000900](90000900/README.md) | Ritchie Grocery Building | Texarkana | `2e49e6ce-995e-4a5d-a85e-7548c2d7f02b` | held | HELD | 2.0 |
| [90000903](90000903/README.md) | Canaan Baptist Church | Texarkana | `48219aa5-3a96-485b-ad65-577f0f96273c` | held | HELD | 3.0 |
| [90001950](90001950/README.md) | Wynn--Price House | Garland | `22fe028a-e259-4af0-8ca8-02bfde14cabb` | held | HELD | 3.2 |
| [92000958](92000958/README.md) | Averitt House | Mount Pleasant | `be73c9bd-ee30-4ef3-9375-6b514086bb3b` | held | HELD | 2.0 |
| [94000822](94000822/README.md) | Neif, Charles J., House | Texarkana | `840357fa-d794-48f0-9772-2438d71a0a03` | held | HELD | 2.8 |
| [98000578](98000578/README.md) | Miller County Courthouse | Texarkana | `6738d634-ada8-4239-aafc-3c8b74c91cfa` | held | HELD | 2.2 |
| [99000155](99000155/README.md) | Wadley, J.K., House | Texarkana | `82c0f964-53a7-4776-980c-b6a658e94c1d` | held | HELD | 2.8 |

## Census refs without a sculpt script yet

- 03001458 US 67, Old, Mandeville — status unmatched, held: structure: tier S, never forced into a building footprint
- 04001029 Confederate Section--Old Rondo Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 04001045 Buhrman--Pharr Hardware Company Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 07000438 Beech Street Brick Street — status unmatched, held: structure: tier S, never forced into a building footprint
- 08000440 Old Arkansas 2--Mayton Segment — status unmatched, held: structure: tier S, never forced into a building footprint
- 08000726 Adams, Wallace, Service Station — status unmatched, held: no defensible footprint: nearest candidate 14.8m score 25.2
- 08000729 East Broad Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 09001254 Beech Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80000778 Whitmarsh, Alvah Horace, House — status unmatched, held: no defensible footprint: nearest candidate 30.6m score 9.4
- 82000864 Kittrell House — status unmatched, held: no defensible footprint: nearest candidate 1.0m score 39.0
- 82002125 Foulke, Claude, House — status unmatched, held: no defensible footprint: nearest candidate 30.9m score 9.1
- 88003210 Kiblah School — status unmatched, held: no defensible footprint: nearest candidate 101.9m score 0.0
