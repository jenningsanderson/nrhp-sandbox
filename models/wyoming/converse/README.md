# Converse County, Wyoming — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `wyoming-converse-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 19 · sculpt scripts: 12 · packages built: 12 · package failures: 0 · census refs without sculpt: 7
- Index counts: `{"entries": 19, "finished": 2, "held": 10, "queued": 0, "unmatched": 7, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00001644](00001644/README.md) | Morton Mansion | Douglas | `4437145c-2cc8-4ee1-80e9-d168111b88a2` | held | HELD | 3.2 |
| [01000965](01000965/README.md) | Officer's Club, Douglas Prisoner of War | Douglas | `2af8f854-e227-4f19-9e5d-8bb6cb634ca2` | held | HELD | 3.1 |
| [04001548](04001548/README.md) | Commerce Block | Glenrock | `7083c3dc-1293-49dd-a2ce-fd88c2d7de36` | held | HELD | 3.1 |
| [08001003](08001003/README.md) | Hotel LaBonte | Douglas | `65e85b76-122d-4b77-b889-b125090ce53c` | held | HELD | 3.0 |
| [100007532](100007532/README.md) | Old Douglas Armory | Douglas | `11e66aab-85a8-4703-9a24-e7178a205652` | held | HELD | 1.9 |
| [79002608](79002608/README.md) | College Inn Bar | Douglas | `fffbeebc-b6f5-4d4e-9656-96e58b54a328` | held | HELD | 2.8 |
| [80004046](80004046/README.md) | Christ Episcopal Church and Rectory | Douglas | `6f6e9457-2fd7-4b3e-b45f-ecba9ec21122` | held | HELD | 2.9 |
| [83004280](83004280/README.md) | Hotel Higgins | Glenrock | `8d8ad694-8317-45db-8745-8b679a7f472a` | held | HELD | 3.0 |
| [87000781](87000781/README.md) | US Post Office--Douglas Main | Douglas | `196a4080-52c3-4c1e-a30a-afad9ac58804` | finished | PASS | 3.6 |
| [94000167](94000167/README.md) | Douglas City Hall | Douglas | `de6e0a80-4c14-4ef0-b17e-377bb61b4721` | held | HELD | 2.6 |
| [94000741](94000741/README.md) | Fremont, Elkhorn & Missouri Valley Railroad Passenger Depot | Douglas | `74a7dd6c-e022-4c53-93a9-5c68733a2e4d` | held | HELD | 2.9 |
| [97001600](97001600/README.md) | Jenne Block | Douglas | `b462fd78-bf02-4098-bc51-bc05eb5cc690` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 00001470 North Douglas Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100008516 South Douglas Residential Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 10001172 Huxtable Ranch Headquarters District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 14001080 Dorr Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 69000187 Fort Fetterman — status unmatched, held: site: tier S, never forced into a building footprint
- 94000272 La Prele Work Center — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 95001074 Braehead Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
