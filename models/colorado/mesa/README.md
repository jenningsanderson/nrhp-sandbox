# Mesa County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-mesa-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 33 · sculpt scripts: 19 · census refs without sculpt: 14
- Index counts: `{"entries": 33, "finished": 0, "held": 19, "queued": 0, "unmatched": 14, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03000402](03000402/README.md) | Crissey, Herbert and Edith, House | Palisade | `dc2f34b2-248c-4fca-8fc2-d4c5a6d789b0` | held | HELD | 2.9 |
| [05000335](05000335/README.md) | Cayton Guard Station | Silt | `cd38f7cc-9f32-42b4-b832-5cdb9228a49d` | held | HELD | 3.4 |
| [13000079](13000079/README.md) | Stranges Grocery | Grand Junction | `1c0fb2da-b501-425d-8b05-3c80b7eaafa3` | held | HELD | 3.3 |
| [80000913](80000913/README.md) | U.S. Post Office | Grand Junction | `10f0428c-c74b-4f65-9296-5ea8251c4478` | held | HELD | 3.5 |
| [82002307](82002307/README.md) | Clifton Community Center and Church | Clifton | `a2b8044a-d2b7-4717-ba67-63fda6446d14` | held | HELD | 3.2 |
| [83001325](83001325/README.md) | Kettle-Jens House | Clifton | `5a3f7f8d-76b3-48ae-af12-9a6313d92022` | held | HELD | 3.1 |
| [92001190](92001190/README.md) | Denver and Rio Grande Western Railroad Depot | Grand Junction | `d9d3a42b-9da9-4d71-bf9e-ff2f5e9cf7fb` | held | HELD | 3.1 |
| [92001410](92001410/README.md) | Hotel St. Regis | Grand Junction | `adebadb9-d311-4815-b174-997aa9ca9622` | held | HELD | 3.3 |
| [92001839](92001839/README.md) | Coates Creek Schoolhouse | Glade Park | `11110056-cbde-45ef-b760-0e6e3f591c95` | held | HELD | 3.3 |
| [93000033](93000033/README.md) | Margery Building | Grand Junction | `f3c0be86-bbf3-42bc-9591-c06e09361aae` | held | HELD | 2.6 |
| [93000200](93000200/README.md) | IOOF Hall | De Beque | `e5f55984-f5c9-4a4a-8af7-e972ac30bfe1` | held | HELD | 3.4 |
| [94000306](94000306/README.md) | Saddlehorn Caretaker's House and Garage | Grand Junction | `d83e2c7e-5d7a-46c8-926a-e27a50d387cb` | held | HELD | 3.4 |
| [94000309](94000309/README.md) | Devils Kitchen Picnic Shelter | Grand Junction | `a23febde-5bfa-43ca-b6e9-3435b09a8f82` | held | HELD | 2.9 |
| [94001012](94001012/README.md) | Handy Chapel | Grand Junction | `1447a4d0-9ebd-4f04-9c69-1ce37ee69179` | held | HELD | 3.2 |
| [95001338](95001338/README.md) | Loma Community Hall | Loma | `b59a3cc3-110d-48ce-ba0f-b55703296967` | held | HELD | 3.1 |
| [96001080](96001080/README.md) | Fruita Museum | Fruita | `8f2391b0-1663-485d-85de-10de42b07f6e` | held | HELD | 3.2 |
| [97000124](97000124/README.md) | Land's End Observatory | Whitewater | `07c52b29-df39-427a-adda-64c48382bcfb` | held | HELD | 3.2 |
| [97001419](97001419/README.md) | Phillips, Harry and Lilly, House | Fruita | `f48da517-6019-4150-a8cb-54390d6c8063` | held | HELD | 2.7 |
| [99000483](99000483/README.md) | Pipe Line School | Glade Park | `454a0469-18a8-4c74-948d-b7698c6bab67` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 02001154 Colorado River Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 03000647 Colorado National Monument Visitor Center Complex — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100001791 TBM Avenger Aircraft N53503 — status unmatched, held: structure: tier S, never forced into a building footprint
- 16000470 Department of Energy Grand Junction Office — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74000589 Convicts' Bread Oven — status unmatched, held: object: tier S, never forced into a building footprint
- 80000912 Cross Land and Fruit Company Orchards and Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84000870 North Seventh Street Historic Residential District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85000218 Fruita Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 91001485 Grand Valley Diversion Dam — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94000305 Saddlehorn Comfort Station — status unmatched, held: no defensible footprint: nearest candidate 261.4m score 0
- 94000307 Serpents Trail — status unmatched, held: structure: tier S, never forced into a building footprint
- 94000308 Saddlehorn Utility Area Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94000310 Rim Rock Drive Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 95000936 De Beque House — status unmatched, held: no defensible footprint: nearest candidate 88.7m score 0
