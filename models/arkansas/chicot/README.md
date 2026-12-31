# Chicot County, Arkansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `arkansas-chicot-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 23 · sculpt scripts: 12 · census refs without sculpt: 11
- Index counts: `{"entries": 23, "finished": 2, "held": 10, "queued": 0, "unmatched": 11, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [05001592](05001592/README.md) | Chicot County Courthouse | Lake Village | `f0ebefc9-cd56-49b3-9121-e61cce0a88cb` | held | PASS | 3.6 |
| [06000910](06000910/README.md) | Eudora City Hall | Eudora | `bdb63763-29ce-43d5-9f37-bf1976ebbfeb` | held | HELD | 2.8 |
| [100007330](100007330/README.md) | Scott Memorial Methodist Episcopal Church | Eudora | `d7aa03f8-8e70-45df-8f05-14cd55a71139` | held | HELD | 2.6 |
| [74000466](74000466/README.md) | Lakeport Plantation | Shives | `8d0356cd-5f52-48c1-84d3-bcc6c816658b` | finished | PASS | 3.8 |
| [91000692](91000692/README.md) | Carlton House | Lake Village | `af366b99-9cef-40f6-b196-fd5d8d3ae6b1` | held | HELD | 3.2 |
| [92000929](92000929/README.md) | Anderson, Dr. A. G., House | Eudora | `fe0b33d0-ee04-4689-b21e-ab17858be8f8` | held | HELD | 3.2 |
| [92001226](92001226/README.md) | Epstein, Sam, House | Lake Village | `2178b0c6-df9d-4ea3-9258-b652b35f0c03` | held | HELD | 3.4 |
| [92001347](92001347/README.md) | Landi, A., General Merchandise Building | Grand Lake | `10489537-feae-47f7-bc67-317e4c436c3f` | held | PASS | 3.6 |
| [92001350](92001350/README.md) | American Legion Post No. 127 Building | Eudora | `e0b7df0b-012a-40e1-b369-4eb16636eb5c` | finished | PASS | 3.6 |
| [93000811](93000811/README.md) | Tushek, John, Building | Lake Village | `3d62fce1-b849-46db-81b5-0b3a8d0255c3` | held | HELD | 3.0 |
| [98000645](98000645/README.md) | First Baptist Church | Eudora | `ea85657a-cc31-49b6-9942-9b921335dfed` | held | HELD | 3.2 |
| [98000916](98000916/README.md) | Lake Village Post Office | Lake Village | `87a22cae-62bb-4976-a042-06904242f094` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 04000490 Chicot County Training School — status unmatched, held: no defensible footprint: nearest candidate 0.0m score 90.0
- 04000508 Harden Family Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 04001034 Davis, M.E., House — status unmatched, held: no defensible footprint: nearest candidate 7.2m score 32.8
- 05000487 McGehee, Dr. E.P., Infirmary — status unmatched, held: no defensible footprint: nearest candidate 84.6m score 0.0
- 06000830 Gregory Dipping Vat — status unmatched, held: structure: tier S, never forced into a building footprint
- 10000789 Dermott Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 11000025 Lake Village Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 11001047 Crenshaw--Burleigh House — status unmatched, held: no defensible footprint: nearest candidate 5.2m score 34.8
- 92001227 New Hope Missionary Baptist Church Cemetery, Historic Section — status unmatched, held: site: tier S, never forced into a building footprint
- 94000466 Dermott Bank & Trust Company Building — status unmatched, held: no defensible footprint: nearest candidate 35.8m score 4.2
- 96000509 Lake Village Confederate Monument — status unmatched, held: object: tier S, never forced into a building footprint
