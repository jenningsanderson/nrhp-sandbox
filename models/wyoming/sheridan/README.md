# Sheridan County, Wyoming — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `wyoming-sheridan-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 29 · sculpt scripts: 15 · packages built: 15 · package failures: 0 · census refs without sculpt: 14
- Index counts: `{"entries": 29, "finished": 0, "held": 15, "queued": 0, "unmatched": 14, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [05001338](05001338/README.md) | Dayton Community Hall | Dayton | `6900538a-a899-42b0-ad10-a2667f26ccc2` | held | HELD | 3.1 |
| [100008015](100008015/README.md) | Stone House, The | Wyarno | `02e4e787-ec70-47b4-96e5-3096d6f7b6aa` | held | HELD | 2.6 |
| [100008514](100008514/README.md) | George, Stephen, Homestead | Sheridan | `ce643583-0aaa-4772-9f34-08fd1a39e9e1` | held | HELD | 3.1 |
| [100008515](100008515/README.md) | First Congregational Church | Sheridan | `b6fe9edb-6a90-405a-a559-8efb3e86f2ad` | held | HELD | 3.0 |
| [13000212](13000212/README.md) | Holy Name Catholic School | Sheridan | `97be2a52-eeff-406d-9d9d-00250b4ccb8c` | held | HELD | 3.1 |
| [13000266](13000266/README.md) | St. Peter's Episcopal Church | Sheridan | `7888f1d5-3ac2-4409-a4fe-d4cd926c1dbc` | held | HELD | 3.2 |
| [16000207](16000207/README.md) | Robinson--Smith House | Sheridan | `04768a16-2f0d-454f-a87a-22de4df9c64a` | held | HELD | 3.1 |
| [16000264](16000264/README.md) | Dayton Mercantile | Dayton | `c94ef355-0fb3-4f1b-b0a7-ef3e02da769f` | held | HELD | 3.0 |
| [66000762](66000762/README.md) | Sheridan Inn | Sheridan | `1c30d637-fae2-4c25-80b2-bda254e10ad6` | held | HELD | 2.8 |
| [80004052](80004052/README.md) | Odd Fellows Hall | Big Horn | `ce7c4526-8535-409c-b287-7044a1ea939e` | held | HELD | 2.8 |
| [84000437](84000437/README.md) | Big Red Ranch Complex | Ucross | `5d89457f-4b9e-473d-8043-a733bdcfd3aa` | held | HELD | 3.0 |
| [84003698](84003698/README.md) | Clearmont Jail | Clearmont | `820fe7b7-3d8f-4ede-aa72-bd2c9fd21806` | held | HELD | 2.8 |
| [84003703](84003703/README.md) | Wissler, Susan, House | Dayton | `45241aa0-728f-4203-8de2-4b38ea1bc6ca` | held | HELD | 2.7 |
| [97001533](97001533/README.md) | Sheridan Flouring Mills, Inc. | Sheridan | `7293eebd-94a9-4001-9a1a-1c0cf8bc1e61` | held | HELD | 3.1 |
| [97001534](97001534/README.md) | Mount View | Sheridan | `e301be6e-67c2-4e03-81d2-3c093e21fb65` | held | HELD | 3.1 |

## Census refs without a sculpt script yet

- 04001234 Sheridan Railroad Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 11000533 Sheridan County Fairgrounds Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 70000675 Trail End — status unmatched, held: held-unmatched: extant mansion, all candidates score 0.0 at 266-299m and are neighbouring houses; footprint missing from match data
- 71000891 Connor Battlefield — status unmatched, held: site: tier S, never forced into a building footprint
- 76001961 Quarter Circle A Ranch — status unmatched, held: held-unmatched complex-partial: 12 contributing buildings, only two unnamed ML candidates inside polygon, neither defensibly principal ranch house
- 81000612 Fort MacKenzie — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82001836 Sheridan County Courthouse — status unmatched, held: site: tier S, never forced into a building footprint
- 82001837 Sheridan Main Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84003701 Johnson Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85000432 CKW Bridge over Powder River — status unmatched, held: structure: tier S, never forced into a building footprint
- 85000433 EAU Arvada Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 85000434 EBF Bridge over Powder River — status unmatched, held: structure: tier S, never forced into a building footprint
- 85000435 ECS Bridge over Big Goose Creek — status unmatched, held: structure: tier S, never forced into a building footprint
- 85000436 ECR Kooi Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
