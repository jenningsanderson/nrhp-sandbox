# Colfax County, New Mexico — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-mexico-colfax-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 29 · sculpt scripts: 16 · census refs without sculpt: 13
- Index counts: `{"entries": 29, "finished": 7, "held": 9, "queued": 0, "unmatched": 13, "publishableRefs": 7}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [06001250](06001250/README.md) | El Raton Theater | Raton | `eda1bba6-9679-42b3-857a-4b5bd10132ca` | held | HELD | 3.4 |
| [100001882](100001882/README.md) | Casa del Gavilan | Cimmaron | `0d013877-075f-4df0-8d4c-e6b020c424f8` | held | HELD | 3.2 |
| [100003458](100003458/README.md) | Cimarron Mercantile | Cimarron | `12c70cfe-60e3-4616-9d75-b75480bfd3d7` | held | HELD | 3.0 |
| [15000026](15000026/README.md) | Immanuel Lutheran Church | Springer | `95b37f71-edd6-470f-a0c7-545f33c7817f` | finished | PASS | 3.6 |
| [70000399](70000399/README.md) | Dorsey Mansion | Abbott | `ccafb18b-ebc1-40bb-a3c8-13dac0d7d9a0` | held | HELD | 3.0 |
| [70000400](70000400/README.md) | Mills House | Springer | `db5f1ad8-4979-41d5-8151-17696942f140` | held | HELD | 3.4 |
| [78001814](78001814/README.md) | St. John's Methodist Episcopal Church | Raton | `dd225ecd-617c-475f-90ca-5430597bc8a1` | finished | PASS | 3.5 |
| [79001538](79001538/README.md) | Cowan, R. H., Livery Stable | Springer | `c3346160-14a3-4439-ae5f-145d2524457f` | finished | PASS | 3.7 |
| [87000882](87000882/README.md) | Colfax County Courthouse | Raton | `5939ad1a-9bc2-4f6b-a011-7096e421588a` | finished | PASS | 3.5 |
| [87000883](87000883/README.md) | Colfax County Courthouse in Springer | Springer | `8b7de2b6-07e3-4dd9-9047-f2c2d50546db` | finished | PASS | 3.5 |
| [93000253](93000253/README.md) | Maxwell--Abreu and North (Martinez) Houses | Cimarron | `7c61aebf-42a1-4a40-8f54-bb81c396fac7` | finished | PASS | 3.5 |
| [96000259](96000259/README.md) | Kearny School | Raton | `e35c4201-7e8e-44c4-9a42-efe55a33de3d` | held | HELD | 3.1 |
| [96000260](96000260/README.md) | Raton Armory | Raton | `bfda4198-9d81-4537-b552-b205ec5d64c9` | finished | PASS | 3.5 |
| [96000261](96000261/README.md) | Columbian School | Raton | `2863cef4-e7fa-430b-a6cf-601cb0aba82a` | held | HELD | 3.1 |
| [96000262](96000262/README.md) | Longfellow School | Raton | `cac235a4-894d-4aab-9afa-52e70299b22c` | held | HELD | 3.2 |
| [96000263](96000263/README.md) | Raton Junior--Senior High School | Raton | `bb01b1b2-46f8-4916-a32c-db827e6cbec5` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 08000230 Original Townsite Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 14000897 Raton Downtown Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 15000605 Raton Pass Scenic Highway — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000474 Raton Pass — status unmatched, held: site: tier S, never forced into a building footprint
- 73001140 Cimmaron Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 77000923 Raton Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78001813 Catskill Charcoal Ovens — status unmatched, held: structure: tier S, never forced into a building footprint
- 79001537 Eagle Nest Dam — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001054 Ring Place, The — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92000249 Dawson Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 94000327 El Vado de las Piedras and the Santa Fe Trail--Colfax County Trail Segments — status unmatched, held: site: tier S, never forced into a building footprint
- 94000328 Point of Rocks Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 95001018 Villa Philmonte Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
