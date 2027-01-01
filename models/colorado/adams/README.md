# Adams County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-adams-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 18 · sculpt scripts: 11 · census refs without sculpt: 7
- Index counts: `{"entries": 18, "finished": 5, "held": 6, "queued": 0, "unmatched": 7, "publishableRefs": 5}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [06000916](06000916/README.md) | Adams County Courthouse | Brighton | `69b7ce8c-b8b6-4d03-8b4a-1db134cb9d69` | finished | PASS | 3.8 |
| [11000655](11000655/README.md) | Robidoux, M.J. Lavina, House | Aurora | `ec8a6f77-3976-41dc-8ce0-043e094bf825` | finished | PASS | 3.6 |
| [12000242](12000242/README.md) | Fuller, Granville, House | Aurora | `1502c009-d03e-4d86-99de-fd7b10d2dfd7` | finished | PASS | 3.6 |
| [16000073](16000073/README.md) | Colorado Sanitary Canning Factory | Brighton | `16dc2d3d-a940-4ee1-930b-15b9b7c47a5a` | held | HELD | 3.4 |
| [79000572](79000572/README.md) | Westminster University | Westminster | `a3396b2a-f76e-4b8f-b20c-a05f9231aa97` | finished | PASS | 3.6 |
| [88002308](88002308/README.md) | Bowles House | Westminster | `e3b37394-6271-41b8-a34a-a7198ae9964b` | finished | PASS | 3.8 |
| [90000868](90000868/README.md) | Harris Park School | Westminster | `6e75cd86-9664-4c07-9db7-b8c98a5d26bf` | held | HELD | 3.4 |
| [96000166](96000166/README.md) | Gregory, William J., House | Westminster | `29c36b98-bdfd-4764-9f1b-1365c4a0fbb3` | held | HELD | 3.4 |
| [96001278](96001278/README.md) | Wilson, Blanche A., House | Aurora | `e9ef27c5-5725-4208-8136-6c231d40d1c0` | held | HELD | 3.4 |
| [97001665](97001665/README.md) | Brighton High School | Brighton | `dc2ad746-5c67-4b20-bb39-7110d579dd13` | held | HELD | 2.4 |
| [99001665](99001665/README.md) | Union High School | Westminster | `ba078ed6-c728-4c6e-a498-fad30b71f24f` | held | HELD | 2.8 |

## Census refs without a sculpt script yet

- 07000811 Bromley Farm--Koizuma Hishinuma Farm — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 10000259 Eastlake Farmers Co-Operative Elevator Company — status unmatched, held: structure: tier S, never forced into a building footprint
- 100009565 Deza Estates — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 13000077 Metzger Farm — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 14000170 Engelbrecht Farm — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94001253 Riverside Cemetery — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 98000024 Thede Farmhouse — status unmatched, held: no defensible footprint: nearest candidate 136.5m score 30
