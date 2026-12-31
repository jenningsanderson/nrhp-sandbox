# Lincoln County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-lincoln-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 42 · sculpt scripts: 30 · packages built: 30 · package failures: 0 · census refs without sculpt: 12
- Index counts: `{"entries": 42, "finished": 3, "held": 27, "queued": 0, "unmatched": 12, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03000586](03000586/README.md) | Wood River Center Grange No. 87 | Shoshone | `af0f09fd-6772-454c-9ca0-60a58f7f2bc6` | finished | PASS | 3.8 |
| [83002355](83002355/README.md) | American Legion Hall | Shoshone | `787dcafd-b2c2-411c-af57-02b2687700e0` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}] |
| [83002356](83002356/README.md) | Anasola, Jose and Gertrude, House | Shoshone | `12bccdbf-d39c-433a-a727-f7fc430ee716` | held | HELD | [{'label': 'Final', 'scores': '4/2/3/3/3 = 3.00'}, {'label': 'Final', 'scores': '4/4/3/3/3 = 3.40'}] |
| [83002357](83002357/README.md) | Arambarri, Galo, Boarding House | Shoshone | `684eea99-836e-461a-9183-27ce9a547c87` | held | HELD | [{'label': 'Final', 'scores': '4/2/2/3/2 = 2.60'}] |
| [83002358](83002358/README.md) | Bate, S. A., Barn and Chicken House | Dietrich | `ac516975-6c58-4147-b60a-4ce0d214bd39` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/3 = 3.20'}, {'label': 'Final', 'scores': '3/4/4/3/3 = 3.40'}] |
| [83002359](83002359/README.md) | Baugh, W. H., House | Shoshone | `a315ecac-03a8-42ea-9588-dc7e9cfa2c42` | finished | PASS | [{'label': 'Final', 'scores': '3/2/3/4/3 = 3.00'}, {'label': 'Final', 'scores': '3/4/4/4/3 = 3.60'}] |
| [83002360](83002360/README.md) | Berriochoa, Ignacio, Farm | Dietrich | `ac797e82-03b6-412e-9199-9ddaa449ed71` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2/3 = 2.80'}, {'label': 'Final', 'scores': '4/3/3/3/3 = 3.20'}] |
| [83002361](83002361/README.md) | Boussuet, Birdie, Farm | Richfield | `651ddea7-92af-4502-8b2b-87584b904f11` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Final', 'scores': '4/3/3/3/3 = 3.20'}] |
| [83002362](83002362/README.md) | Byrne, Tom, House | Shoshone | `074bf001-9d5e-4894-a772-bb520d8b1d24` | held | HELD | [{'label': 'Final', 'scores': '3/3.5/3/3.5/2.5 = 3.10'}] |
| [83002365](83002365/README.md) | Darrah House and Water Tank House | Shoshone | `8985bc1a-809d-44f3-a246-d5635f0bd527` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3.5/3.5 = 3.40'}] |
| [83002366](83002366/README.md) | Dill, Charles W., House | Shoshone | `fc90f120-68f8-4719-8846-2940030a40e6` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3/2.5/2.5 = 3.00'}] |
| [83002368](83002368/README.md) | Gaches, George H., Cellar and Ice House | Shoshone | `a193b3bd-2039-428e-a350-313e413df6df` | held | HELD | [{'label': 'Final', 'scores': '3/3.5/2.5/3/3 = 3.00'}] |
| [83002372](83002372/README.md) | J.C. Penney Company Building | Shoshone | `be4d6630-a2e6-4e5a-b300-d04095a0aa6a` | held | HELD | [{'label': 'Final', 'scores': '3/3.5/2.5/3.5/2.5 = 3.00'}] |
| [83002373](83002373/README.md) | Johnson, Louis, Barn | Richfield | `36e71eac-3a44-479a-90df-dca2b5e60aaf` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3/3/2.5 = 3.10'}] |
| [83002374](83002374/README.md) | Johnson, Louis, Water Tank House | Richfield | `841b325b-882a-484b-b524-7b5302c2808c` | held | HELD | 3.6 |
| [83002375](83002375/README.md) | Johnson, Quet, Farm | Richfield | `4fc0bf12-056c-4aeb-8032-7a2d7a9e925d` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3/2.5/3 = 3.10'}] |
| [83002378](83002378/README.md) | Lemmon Hardware Store | Richfield | `9f9cacfd-0b74-4d81-b5c2-4b18024ef596` | held | HELD | [{'label': 'Final', 'scores': '3/3.5/3/2.5/2.5 = 2.90'}] |
| [83002379](83002379/README.md) | Murphy, W. H., House | Shoshone | `3ca96b2d-b8c6-4528-a22d-f456f00630cf` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2.5 = 2.90'}] |
| [83002380](83002380/README.md) | Myers School | Shoshone | `ab4b5e3b-a97b-4649-83eb-51b4408a4e5f` | held | HELD | [{'label': 'Final', 'scores': '3/3.5/2.5/2.5/2.5 = 2.80'}] |
| [83002381](83002381/README.md) | Newman, A. G., House | Shoshone | `a3474f14-ffab-4a83-a967-7d7f93142709` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3/2.5/2.5 = 3.00'}] |
| [83002382](83002382/README.md) | Olley, Thomas, House | Shoshone | `1f930e7e-8c6c-4486-8911-6faac8a63e0d` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3/3/2.5 = 3.00'}] |
| [83002383](83002383/README.md) | Oughton, Jack, House | Shoshone | `99ed0aa9-c411-4a78-8dfb-fbae97eaea2a` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2.5/2.5 = 2.80'}] |
| [83002384](83002384/README.md) | Paul, Denton J., Water Tank | Dietrich | `214510ce-6580-481b-bd8f-49731dd45f0d` | held | HELD | [{'label': 'Final', 'scores': '4/4/3.5/3.5/2 = 3.4'}] |
| [83002386](83002386/README.md) | Richfield Pump House | Richfield | `603324a7-a30a-45a6-ad28-8ad3b8a583c7` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3/3/2 = 3.0'}] |
| [83002387](83002387/README.md) | Ritter, William M., House | Shoshone | `0800df04-59fc-425a-97c1-6d0515545426` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3/3/2.5 = 3.0'}] |
| [83002389](83002389/README.md) | Silva, Arthur D., Ranch | Shoshone | `0264bc1c-ff3a-41c8-8cb8-561c6ab71d43` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3/3/2.5 = 3.1'}, {'label': 'Final', 'scores': '3.5/3.5/3/3/2.5 = 3.1'}] |
| [83002391](83002391/README.md) | Silva, Manuel, Barn | Shoshone | `c8e4c52a-8e5d-4cb7-a9e5-7ce52a76df96` | held | HELD | [{'label': 'Final', 'scores': '3/3/2.5/3/2.5 = 2.8'}] |
| [83002392](83002392/README.md) | Turner, John G., House | Richfield | `d226566c-0b9a-4ef6-a0e6-fbf4268e183f` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3/3.5/2 = 3.1'}] |
| [83002393](83002393/README.md) | Purdum Livery Stable | Shoshone | `fb3920e8-2501-48d5-af79-51ddc819f220` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3/2 = 3.1'}] |
| [98001173](98001173/README.md) | Shoshone Historic District (Boundary Increase) | Shoshone | `8b3acc00-5f9d-4a44-a0b5-e10f47b36f0e` | finished | PASS | 3.9 |

## Census refs without a sculpt script yet

- 75000636 Shoshone Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83002363 Custer Slaughter House — status unmatched, held: no defensible footprint: nearest candidate 433.9m score 0.0
- 83002364 Darrah, Ben, Water Tank and Well House — status unmatched, held: no defensible footprint: nearest candidate 149.7m score 0.0
- 83002367 Eskelton, Alvin, Barn — status unmatched, held: no defensible footprint: nearest candidate 22.4m score 17.6
- 83002369 Gooding, Thomas, Water Tank House — status unmatched, held: no defensible footprint: nearest candidate 132.9m score 0.0
- 83002370 Gottfried, Gehrig, Cabin — status unmatched, held: no defensible footprint: nearest candidate 0.0m score 90.0
- 83002371 Hunt, Daniel A., House — status unmatched, held: no defensible footprint: nearest candidate 3.2m score 36.8
- 83002376 Kohl, W. S., Barn — status unmatched, held: no defensible footprint: nearest candidate 0.0m score 90.0
- 83002377 Laine, James H., Barn — status unmatched, held: no defensible footprint: nearest candidate 147.7m score 0.0
- 83002385 Phelphs, Kenneth G., Barn — status unmatched, held: no candidate within 73.8m of precise UTM locator; nearest irregular overscale, identity unproven (possibly demolished/ML-missed)
- 83002388 Silva, Arthur D., Flume — status unmatched, held: structure: tier S, never forced into a building footprint
- 83002390 Silva, Arthur D., Water Tank — status unmatched, held: round tank 3.66m dia; only nearby outline 539.8m2 merged blob 24.6m away, centroid 43m off; no footprint at UTM locator
