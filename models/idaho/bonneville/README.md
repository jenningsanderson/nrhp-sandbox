# Bonneville County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-bonneville-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 31 · sculpt scripts: 19 · packages built: 19 · package failures: 0 · census refs without sculpt: 12
- Index counts: `{"entries": 31, "finished": 9, "held": 10, "queued": 0, "unmatched": 12, "publishableRefs": 9}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02000802](02000802/README.md) | Holy Rosary Church | Idaho Falls | `624ce506-9e24-4aef-ad71-092c10548f4d` | held | HELD | [{'label': 'Final', 'scores': '4/4/3.5/3.5/3 = 3.60'}] |
| [100009872](100009872/README.md) | St. John Lutheran Church | Idaho Falls | `e1b4600f-f948-4018-a5b4-65b5c5cbc07e` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3/3.5/3 = 3.30'}] |
| [73000681](73000681/README.md) | Iona Meetinghouse | Iona | `3f04cf9a-01af-494b-bde8-10da6c66f9ab` | finished | PASS | [{'label': 'Final', 'scores': '4/3.5/3.5/3.5/3.5 = 3.60'}] |
| [77000458](77000458/README.md) | Trinity Methodist Church | Idaho Falls | `7c29881b-5003-4796-8e8e-798a69f2e0d1` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3 = 3.40'}] |
| [78001052](78001052/README.md) | First Presbyterian Church | Idaho Falls | `18780454-52de-4e18-aae1-4ffe52577866` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3.5/3.5/2.5 = 3.20'}] |
| [79000781](79000781/README.md) | Bonneville County Courthouse | Idaho Falls | `3959c54f-bb6d-4b2c-bef3-20243abc6251` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}] |
| [79000782](79000782/README.md) | U.S. Post Office | Idaho Falls | `23f1e777-c174-43b3-9641-9a3e8373dbc7` | finished | PASS | 3.6 |
| [79000783](79000783/README.md) | Shelton L.D.S. Ward Chapel | Ririe | `289ce820-c75b-410f-aa67-41ce4c0fb4a0` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/4 = 3.40'}, {'label': 'Final', 'scores': '4/3/4/4/4 = 3.80'}] |
| [84001032](84001032/README.md) | Bonneville Hotel | Idaho Falls | `d960b052-2fb5-4ce1-b9aa-21855a16a135` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/4 = 3.40'}, {'label': 'Final', 'scores': '3/4/3/3/4 = 3.40'}] |
| [84001037](84001037/README.md) | Farmers and Merchants Bank Building | Idaho Falls | `3e370fd2-fc30-477c-88fc-b50905a4d142` | finished | PASS | 3.6 |
| [84001039](84001039/README.md) | Hasbrouck Building | Idaho Falls | `6763c214-e12a-4296-8b8e-569445390283` | finished | PASS | 3.6 |
| [84001042](84001042/README.md) | Hotel Idaho | Idaho Falls | `03e85e6f-6c65-4e41-89c4-6913d55fdc87` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/4/4 = 3.40'}, {'label': 'Final', 'scores': '3/3/4/4/4 = 3.60'}] |
| [84001090](84001090/README.md) | I.O.O.F. Building | Idaho Falls | `c26d54ea-a819-4576-8eb9-20a6bf183836` | finished | PASS | 3.8 |
| [84001092](84001092/README.md) | Idaho Falls City Building | Idaho Falls | `2d662795-7bbc-46b2-95e7-060236028c82` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/3/2 = 3.00'}] |
| [84001093](84001093/README.md) | Idaho Falls Public Library | Idaho Falls | `d26a18c2-ba70-4abe-b378-482aab736ec9` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}] |
| [84001095](84001095/README.md) | Kress Building | Idaho Falls | `ab2a45e7-1658-414e-9efa-81ca1e844f56` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/4/2 = 3.20'}] |
| [84001096](84001096/README.md) | Montgomery Ward Building | Idaho Falls | `bec41d8a-e0c6-4f3f-b8ea-419272ed3965` | finished | PASS | 3.8 |
| [84001101](84001101/README.md) | Shane Building | Idaho Falls | `cb67f903-366e-4d8d-9fcb-a16b5039c75b` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/4/4 = 3.60'}] |
| [84001102](84001102/README.md) | Underwood Hotel | Idaho Falls | `d1558540-6d12-408a-834f-34e836ae792b` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/2 = 3.00'}] |

## Census refs without a sculpt script yet

- 08000868 Art Troutner Houses Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100002771 Palisades Dam and Powerplant Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74000734 Eagle Rock Ferry — status unmatched, held: site: tier S, never forced into a building footprint
- 84001035 Douglas-Farr Building — status unmatched, held: no defensible footprint: nearest candidate 34.1m score 20.1
- 84001099 Rocky Mountain Bell Telephone Company Building — status unmatched, held: no defensible footprint: nearest candidate 15.4m score 24.6
- 91001713 Beckman, Oscar and Christina, Farmstead — status unmatched, held: no defensible footprint: nearest candidate 360.7m score 30.0
- 91001714 New Sweden School — status unmatched, held: no defensible footprint: nearest candidate 39.3m score 0.7
- 92000414 Sealander, Carl S. and Lizzie, Farmstead — status unmatched, held: no defensible footprint: nearest candidate 283.6m score 30.0
- 92001414 Beckman, Andrew and Johanna M., Farm — status unmatched, held: no defensible footprint: nearest candidate 353.8m score 30.0
- 93000388 Ridge Avenue Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97000863 Eleventh Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97001126 Idaho Falls Airport Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
