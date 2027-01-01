# Park County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-park-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 26 · sculpt scripts: 12 · census refs without sculpt: 14
- Index counts: `{"entries": 26, "finished": 0, "held": 12, "queued": 0, "unmatched": 14, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000739](00000739/README.md) | Como School | Como | `5657c37e-f389-4ada-b6fd-c036a8a27663` | held | HELD | 3.1 |
| [01000033](01000033/README.md) | Colorado Salt Works | Hartsel | `72b18cd6-4dc5-40d2-8516-3649115bacc8` | held | HELD | 3.0 |
| [07001395](07001395/README.md) | Fairplay Hotel | Fairplay | `367e3556-bbc4-447c-a0da-0c0b16400fde` | held | HELD | 2.7 |
| [100006292](100006292/README.md) | Spring House-Moynahan House | Alma | `42ae2d20-6b94-4923-8b61-8ac36b7b2606` | held | HELD | 1.7 |
| [74000590](74000590/README.md) | South Park Lager Beer Brewery | Fairplay | `197d9bcd-e1d0-4846-bf30-870e2b42da76` | held | HELD | 3.1 |
| [74000591](74000591/README.md) | Summer Saloon | Fairplay | `700b5cbd-bc37-4c1c-9001-a8622e02478b` | held | HELD | 2.8 |
| [77000382](77000382/README.md) | South Park Community Church | Fairplay | `e83f0f5c-698d-41f6-9e2a-62e48db54665` | held | HELD | 3.1 |
| [79000618](79000618/README.md) | Park County Courthouse and Jail | Fairplay | `96713429-9184-4ec2-adaf-bc28337f57ab` | held | HELD | 3.5 |
| [83003880](83003880/README.md) | Como Roundhouse, Railroad Depot and Hotel Complex | Como | `2af40ea8-7847-4615-9bf7-96824125d1af` | held | HELD | 2.6 |
| [85000084](85000084/README.md) | Glenisle | Bailey | `cf80609b-4b7d-48f1-907d-22ffde3a7f57` | held | HELD | 2.8 |
| [85001060](85001060/README.md) | Tarryall School | Tarryall | `70fffbaa-7e08-4418-adf8-1fc5ec5cad98` | held | HELD | 3.1 |
| [98001554](98001554/README.md) | Jefferson Denver South Park and Pacific Railroad Depot | Jefferson | `f590156f-9585-4382-b814-d62a363f9499` | held | HELD | 2.9 |

## Census refs without a sculpt script yet

- 00001194 Wahl Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 01000032 Salt Works Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 02001142 EM Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 08000345 Trout Creek--Annex--Settele Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100000788 Tarryall Rural Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100000842 Como Cemetery — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100002221 South Platte River Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 10000434 Shawnee — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100009925 Victor Williams Homestead-Sprague Sand Creek Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 14000899 South Park City Museum — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 16000154 Guiraud-McDowell Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80000919 Estabrook Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 93001108 Boreas Railroad Station Site — status unmatched, held: site: tier S, never forced into a building footprint
- 99001667 Buckley Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
