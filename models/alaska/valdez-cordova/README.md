# Valdez-Cordova County, Alaska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `alaska-valdez-cordova-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 23 · sculpt scripts: 8 · packages built: 8 · package failures: 0 · census refs without sculpt: 15
- Index counts: `{"entries": 23, "finished": 2, "held": 6, "queued": 0, "unmatched": 15, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02001460](02001460/README.md) | Copper River and Northwestern Railway Bunkhouse and Messhouse | Chitina | `a8930c6c-57db-4d52-b897-80cfb540078d` | held | HELD | 3.3 |
| [12000492](12000492/README.md) | Pioneer Igloo Hall Number 19 | Cordova | `26cf712c-af05-4558-afa0-6851c2647560` | held | HELD | 2.7 |
| [77001571](77001571/README.md) | Cordova Post Office and Courthouse | Cordova | `f67f8e0e-3fe6-4a1e-ac1b-bbe06aabbc9a` | held | HELD | 3.2 |
| [77001579](77001579/README.md) | Gakona Roadhouse | Gakona | `9564660b-6dec-46b3-8139-a4cc64b7a3f4` | held | HELD | 3.3 |
| [78003421](78003421/README.md) | McCarthy General Store | McCarthy | `fc075c69-8448-4f16-94ed-38aaebc1eed0` | held | HELD | 3.0 |
| [79003752](79003752/README.md) | McCarthy Power Plant | McCarthy | `941ecbc5-4d84-4c3f-ba34-59a4003e6e44` | finished | PASS | 3.5 |
| [79003763](79003763/README.md) | Chitina Tin Shop | Chitina | `d80cd0ff-4f2d-4e4d-8db1-3f407c82c4ab` | held | HELD | 3.2 |
| [80004578](80004578/README.md) | St. Michael the Archangel Church | Cordova | `fc8de3a4-837c-4783-9af5-bdab7853aed4` | finished | PASS | 3.7 |

## Census refs without a sculpt script yet

- 00000293 Million Dollar Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 00000659 Bremner Historic Mining District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 01000024 Gakona Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 05000728 Cape Hinchinbrook Light Station — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 73002275 Copper River and Northwestern Railway — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74002320 Chilkat Oil Company Refinery Site — status unmatched, held: site: tier S, never forced into a building footprint
- 75002157 Cape St. Elias Lighthouse — status unmatched, held: structure: tier S, never forced into a building footprint
- 77001542 Bering Expedition Landing Site — status unmatched, held: site: tier S, never forced into a building footprint
- 78003420 Kennecott Mines — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80004566 Reception Building — status unmatched, held: no defensible footprint: nearest candidate 271m away; Reception Building (Cordova) not in Overture near NRHP point, tier C
- 82004899 Red Dragon Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85002999 Chisana Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97000432 Kansky's — status unmatched, held: no defensible footprint: no Overture candidates within search radius at remote Slana site, tier C
- 97000553 Chistochina Trading Post — status unmatched, held: no defensible footprint: no Overture candidates within search radius at Gakona junction site, tier C
- 98000077 Valdez Trail--Copper Bluff Segment — status unmatched, held: site: tier S, never forced into a building footprint
