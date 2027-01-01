# Gunnison County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-gunnison-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 21 · sculpt scripts: 14 · census refs without sculpt: 7
- Index counts: `{"entries": 21, "finished": 1, "held": 13, "queued": 0, "unmatched": 7, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00001195](00001195/README.md) | Rimrock School | Sapinero | `cbe88797-f026-475f-9b5f-2526b8bfd2df` | finished | PASS | 3.6 |
| [01000444](01000444/README.md) | Crested Butte Denver and Rio Grande Railroad Depot | Crested Butte | `ad055cfe-afed-42d8-95f2-1135e21312cb` | held | HELD | 2.4 |
| [04001425](04001425/README.md) | Vienna Bakery--Johnson Restaurant | Gunnison | `02514f37-74f6-4c28-9def-6a0e40e61dbe` | held | HELD | 2.7 |
| [16000783](16000783/README.md) | Marble Jailhouse | Marble | `33fe13f4-f125-4469-b197-b22a989084dd` | held | HELD | 2.8 |
| [84000853](84000853/README.md) | Fisher-Zugelder House and Smith Cottage | Gunnison | `9dc8e0d4-350b-4445-ab5a-7cb5cd9a42a8` | held | HELD | 2.8 |
| [84000857](84000857/README.md) | Webster Building | Gunnison | `4004deb1-cf91-45fc-a888-45f9d787fdff` | held | HELD | 2.7 |
| [85001493](85001493/README.md) | Crystal Mill | Crystal | `ddf6b345-ca10-42de-a9df-38acb5876dba` | held | HELD | 2.3 |
| [89000987](89000987/README.md) | Parry, William D., House | Marble | `a42a13f3-ec46-4ee7-803c-42566b42637e` | held | HELD | 3.0 |
| [89000988](89000988/README.md) | Marble Town Hall | Marble | `fceb5729-e382-4028-86d0-e3fcd1449880` | held | HELD | 2.6 |
| [89000989](89000989/README.md) | Marble High School | Marble | `dd71c730-0829-440f-8ce1-2c1a398c93ce` | held | HELD | 3.1 |
| [89000990](89000990/README.md) | St. Paul's Church | Marble | `ecb812e1-4f27-478f-9363-d96a67910cf7` | held | HELD | 2.6 |
| [96000355](96000355/README.md) | Haxby House | Marble | `9b78773f-eacf-4ae1-a2a4-0b2653379021` | held | HELD | 2.8 |
| [98000293](98000293/README.md) | Edgerton House | Gunnison | `89ff2b4f-2578-4372-9b8d-4061326f82e6` | held | HELD | 2.2 |
| [99001146](99001146/README.md) | Marble City State Bank Building | Marble | `16c724ba-1937-44d9-8177-ba87d7d63842` | held | HELD | 2.9 |

## Census refs without a sculpt script yet

- 01000738 Town of Crested Butte (Boundary Increase and Boundary Decrease) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 02001151 Gunnison River Bridge II — status unmatched, held: structure: tier S, never forced into a building footprint
- 02001152 Gunnison River Bridge I — status unmatched, held: structure: tier S, never forced into a building footprint
- 16000667 Johnson Stage Station — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74002279 Town of Crested Butte — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79000610 Marble Mill Site — status unmatched, held: site: tier S, never forced into a building footprint
- 80004632 Alpine Tunnel Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
