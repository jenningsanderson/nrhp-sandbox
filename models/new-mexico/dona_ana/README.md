# Dona Ana County, New Mexico — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-mexico-dona_ana-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 30 · sculpt scripts: 15 · census refs without sculpt: 15
- Index counts: `{"entries": 30, "finished": 7, "held": 8, "queued": 0, "unmatched": 15, "publishableRefs": 7}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03000735](03000735/README.md) | Phillips Chapel CME Church | Las Cruces | `8509d75a-7f8b-4953-b03b-8c3a1953a925` | held | HELD | 3.4 |
| [03001352](03001352/README.md) | Rio Grande Theatre | Las Cruces | `9548f8ed-944b-4bed-88fa-a8e9e1b2b2cd` | held | HELD | 3.0 |
| [04000981](04000981/README.md) | Branigan, Thomas, Memorial Library | Las Cruces | `6e943b7c-ed2d-4387-bbd2-2cf70ae0672d` | held | HELD | 3.4 |
| [100000630](100000630/README.md) | Dunbar, Paul Laurence, Elementary School | Vado | `1afa326a-20a4-4322-b327-d1bcc54da206` | finished | PASS | 3.5 |
| [14000444](14000444/README.md) | Jones, Frank and Amelia, House | La Mesa | `fc0b6297-7f5b-49c2-8f5a-6890e4ad0875` | finished | PASS | 3.5 |
| [15000039](15000039/README.md) | Mesilla Park Elementary School | Las Cruces | `1d78aaf9-420b-4ea2-a557-0ce956e5d3a5` | held | HELD | 3.1 |
| [15000262](15000262/README.md) | Chope's Town Cafe and Bar | La Mesa | `5e86ef7d-86f4-4247-9ea6-1e3a28565760` | held | HELD | 3.3 |
| [78001815](78001815/README.md) | Barela-Reynolds House | Mesilla | `0ba430e4-feed-485e-9785-4c3ac43ecc62` | held | HELD | 3.0 |
| [85001386](85001386/README.md) | Our Lady of Purification Catholic Church | Dona Ana | `59dcefce-a060-40b4-8f54-7968a039382c` | finished | PASS | 3.6 |
| [88001546](88001546/README.md) | Air Science | Las Cruces | `a3c9657c-cd27-4f2e-8f96-14e722923ceb` | finished | PASS | 3.9 |
| [88001547](88001547/README.md) | Foster Hall | Las Cruces | `bc6e0d11-5580-491b-8437-b183c4185b8d` | held | HELD | 3.0 |
| [88001548](88001548/README.md) | Goddard Hall | Las Cruces | `a713f23d-5d7b-4822-b63e-d7cbbe50bc32` | held | HELD | 3.4 |
| [88001549](88001549/README.md) | University President's House | Las Cruces | `56b6a7d5-b1fb-4737-8d15-4df1fa62a4c4` | finished | PASS | 3.5 |
| [91000352](91000352/README.md) | Hadley--Ludwick House | Las Cruces | `414e10b1-f44c-486d-9d97-a1484e0008f1` | finished | PASS | 3.6 |
| [92001817](92001817/README.md) | San Jose Church | La Mesa | `7ccdda12-6cfd-4da9-8116-dffc3cb6382f` | finished | PASS | 3.5 |

## Census refs without a sculpt script yet

- 06000155 Bentley, L.B., General Merchandise — status unmatched, held: candidates >=259m score0; cluster footprints unassignable among complex; site-plan follow-up
- 08000791 Green Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 100001437 Tortugas Pueblo Fiesta of Our Lady of Guadalupe — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 16000161 Mesilla Park Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000475 Mesilla Plaza — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 70000401 Fort Selden — status unmatched, held: site: tier S, never forced into a building footprint
- 74001195 International Boundary Marker No. 1, U.S. and Mexico — status unmatched, held: object: tier S, never forced into a building footprint
- 76001195 Armijo, Nestor, House — status unmatched, held: no surviving house-scale footprint at documented corner; likely demolished/redeveloped
- 82003323 La Mesilla Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85000786 Alameda-Depot Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85001669 Mesquite Street Original Townsite Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85003541 Launch Complex 33 — status unmatched, held: site: tier S, never forced into a building footprint
- 96001042 Dona Ana Village Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97000734 Rio Grande Bridge at Radium Springs — status unmatched, held: structure: tier S, never forced into a building footprint
- 97000822 Elephant Butte Irrigation District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
