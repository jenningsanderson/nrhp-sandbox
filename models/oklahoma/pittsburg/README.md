# Pittsburg County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-pittsburg-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 31 · sculpt scripts: 19 · census refs without sculpt: 12
- Index counts: `{"entries": 31, "finished": 7, "held": 12, "queued": 0, "unmatched": 12, "publishableRefs": 7}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000242](00000242/README.md) | Federal Building and US Courthouse | McAlester | `3de93b32-f231-4d6b-bb7a-6040cf85ad78` | finished | PASS | 3.5 |
| [03000513](03000513/README.md) | OKLA Theater | McAlester | `d170b42a-14f8-43f0-9137-9adcc4d990fd` | held | HELD | 3.1 |
| [06000486](06000486/README.md) | L'Ouverture Gymnasium | McAlester | `0805c67f-8cb8-460f-8858-bc82f3e32542` | finished | PASS | 3.6 |
| [100001594](100001594/README.md) | Saints Cyril and Methodius Russian Orthodox Greek Catholic Church | Hartshorne | `f06a786e-04ec-4f19-b0c7-55f4f25b894f` | held | HELD | 3.4 |
| [13000393](13000393/README.md) | International Temple, Supreme Assembly, Order of the Rainbow for Girls | McAlester | `e0f6b100-89ef-440b-ad0b-c98c6d7df049` | held | HELD | 3.4 |
| [79002021](79002021/README.md) | Busby Office Building | McAlester | `61b2a27b-2fba-4367-812c-7778bac086d8` | held | HELD | 3.4 |
| [79002022](79002022/README.md) | Busby Theatre | McAlester | `91d3385a-e8c9-46ec-b911-4bdf26462225` | held | HELD | 3.3 |
| [80003295](80003295/README.md) | Canadian Jail and Livery Stable | Canadian | `cca688a9-2cf1-4f0b-87e8-9553fbdf4253` | held | HELD | 3.2 |
| [80003296](80003296/README.md) | St. Joseph's Catholic Church | Krebs | `875db3b9-99bb-4b08-b923-64506baa1f5f` | finished | PASS | 3.6 |
| [80004288](80004288/README.md) | McAlester DX | McAlester | `ced549ec-8c29-471d-93ea-71b3f191cc0a` | held | HELD | 3.4 |
| [80004289](80004289/README.md) | McAlester House | McAlester | `ac6bb5c3-d1ea-4390-8a5e-fd291927fb34` | finished | PASS | 3.5 |
| [80004290](80004290/README.md) | Mine Rescue Station Building | McAlester | `a33b3607-2c16-4cdf-a1d8-f9da59bf27be` | finished | PASS | 3.6 |
| [80004521](80004521/README.md) | McAlester Scottish Rite Temple | McAlester | `c0d482f3-3aba-40f2-878b-7bf3ee8204e0` | held | HELD | 3.5 |
| [84003415](84003415/README.md) | Pittsburg County Courthouse | McAlester | `f68a6926-e16b-4537-94ab-4fa1d4b3595c` | finished | PASS | 3.6 |
| [88001411](88001411/README.md) | Cole Chapel School | Hartshorne | `223e0321-6fe6-424f-8bfa-1b1f74e7270b` | held | HELD | 3.5 |
| [88001412](88001412/README.md) | McAlester Armory | McAlester | `cfe27613-308c-432d-a861-ff7f31b8a266` | finished | PASS | 3.6 |
| [88001414](88001414/README.md) | New State School | Hartshorne | `23073de0-3d01-48e5-9dab-cd500ae89b2f` | held | HELD | 3.4 |
| [88001417](88001417/README.md) | Tipton Ridge School | Blocker | `d327d846-3817-49b5-83ef-370670c5b71c` | held | HELD | 3.4 |
| [95001408](95001408/README.md) | Aldridge Hotel | McAlester | `c7fc07bb-0c6a-4911-af81-62946c81d1d0` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

- 05000615 Warden's House — status unmatched, held: no defensible footprint: nearest candidate 12.9m score 27.1
- 08000853 Rock Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 15000065 McAlester Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 72001076 Perryville — status unmatched, held: site: tier S, never forced into a building footprint
- 73001568 Blackburn's Station Site — status unmatched, held: site: tier S, never forced into a building footprint
- 79002019 Choate Cabin — status unmatched, held: no defensible footprint: nearest candidate 10.0m score 30.0
- 79002020 Hokey's Drugstore — status unmatched, held: no defensible footprint: nearest candidate 3.4m score 36.6
- 79002023 Southern Ice and Cold Storage Company — status unmatched, held: no defensible footprint: nearest candidate 0.0m score 90.0
- 79003139 First Presbyterian Church — status unmatched, held: no defensible footprint: nearest candidate 273.8m score 0.0
- 80003297 Mass Grave of the Mexican Miners — status unmatched, held: site: tier S, never forced into a building footprint
- 88001413 Lee, Jeff, Park Bath House and Pool — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88001415 Pittsburg School and Gymnasium — status unmatched, held: no defensible footprint: nearest candidate 308.8m score 0.0
