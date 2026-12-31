# Nome County, Alaska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `alaska-nome-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 15 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 11
- Index counts: `{"entries": 15, "finished": 1, "held": 3, "queued": 0, "unmatched": 11, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000149](00000149/README.md) | St. Joseph's Catholic Church, Old | Nome | `3c5f42bf-c420-498c-b45d-fcd972248331` | finished | PASS | 4.0 |
| [01001117](01001117/README.md) | Teller Mission Orphanage | Brevig Mission | `ad4234df-8e2c-4ae0-9818-3ba9c8f1395e` | held | HELD | 3.3 |
| [77000219](77000219/README.md) | Berger, Jacob, House | Nome | `aa42bab2-530c-453b-9209-ea59530e2b37` | held | HELD | 3.3 |
| [80000760](80000760/README.md) | Solomon Roadhouse | Solomon | `c7a83032-e849-4ed7-98ef-80ca5899a27a` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

- 01000109 Council City and Solomon River Railroad — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 01000232 Swanberg Dredge — status unmatched, held: structure: tier S, never forced into a building footprint
- 02000536 Bureau of Indian Affairs Unalakleet School — status unmatched, held: no defensible footprint: documented 68x40 ft two-and-a-half-story school (253m2 + 1954 addition); largest nearby candidate 152.2m2 at 30.1m, rest fragments/outbuildings (too small)
- 74000441 Norge Storage Site — status unmatched, held: no defensible footprint: nearest candidate 154.1m away, unnamed; Norge storage building not identifiable in Overture
- 76000361 Cape Nome Roadhouse — status unmatched, held: no candidate footprint within 300m of NRHP point (Cape Nome Roadhouse not in Overture; possibly demolished)
- 76000362 Lindblom, Erik, Placer Claim — status unmatched, held: site: tier S, never forced into a building footprint
- 76000363 Snow Creek Placer Claim No. 1 — status unmatched, held: site: tier S, never forced into a building footprint
- 77000221 Fort St. Michael — status unmatched, held: complex: Fort St. Michael contributing buildings (3) not individually identifiable; nearest candidate 49.4m unnamed, no name/size convergence
- 77000223 Pilgrim Hot Springs — status unmatched, held: no candidate footprint within 300m of NRHP point (Pilgrim Hot Springs complex not in Overture)
- 78000535 Cape Nome Mining District Discovery Sites — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80000759 Discovery Saloon — status unmatched, held: no candidate footprint within 300m of NRHP point (Discovery Saloon not in Overture; possibly demolished)
