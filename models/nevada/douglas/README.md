# Douglas County, Nevada — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `nevada-douglas-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 24 · sculpt scripts: 17 · census refs without sculpt: 7
- Index counts: `{"entries": 24, "finished": 2, "held": 15, "queued": 0, "unmatched": 7, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000338](00000338/README.md) | Farmers' Bank of Carson Valley | Minden | `29e4274f-85ed-4ccb-860f-1bb91f3ac3eb` | held | HELD | 3.1 |
| [01000586](01000586/README.md) | Gale, Lena N., Cabin | Zephyr Cove | `b70d5e34-c36f-45d8-90b3-d697301d30f8` | held | HELD | 2.6 |
| [04000728](04000728/README.md) | Reese--Johnson--Virgin House | Genoa | `5e97614e-229a-4785-b0dd-0485691643f6` | held | HELD | 3.4 |
| [08000033](08000033/README.md) | Gardnerville Elementary School | Gardnerville | `12951393-ef9c-495b-8c57-85b18e30f429` | held | HELD | 2.6 |
| [08000034](08000034/README.md) | Minden Elementary School | Minden | `3e2da93e-f241-40ce-ae1e-1f995337a807` | held | HELD | 2.9 |
| [78001721](78001721/README.md) | Minden Flour Milling Company | Minden | `351bb2c8-411d-4178-b95f-b055945083d2` | held | HELD | 2.9 |
| [79001462](79001462/README.md) | Carson Valley Hospital | Gardnerville | `cce9ed14-87ad-4fc8-a1a3-0afbed6c29fa` | finished | PASS | 3.5 |
| [79001463](79001463/README.md) | Lake Shore House | Glenbrook | `adcb6cd3-86c9-4852-8c8c-6e4db6b145e5` | held | HELD | 2.8 |
| [80002466](80002466/README.md) | Home Ranch | Minden | `cd31818b-67bf-4045-8fde-6a771a623c97` | held | HELD | 2.9 |
| [83004184](83004184/README.md) | Carson Valley Improvement Club Hall | Minden | `fe9d22a3-2de2-492d-8e6e-d18d8609a3bb` | held | HELD | 2.3 |
| [86002261](86002261/README.md) | Minden Wool Warehouse | Minden | `5e432b0f-a3c3-4e05-a6e4-1319f2428b79` | held | HELD | 3.2 |
| [86002262](86002262/README.md) | Minden Inn | Minden | `171eec1e-323c-4c6d-8c6c-33ef1dc729b0` | held | HELD | 3.2 |
| [86002263](86002263/README.md) | Minden Butter Manufacturing Company | Minden | `add8987b-534b-4949-b58c-b1da0a4b4a95` | held | HELD | 2.6 |
| [86002264](86002264/README.md) | Farmers Bank of Carson Valley | Minden | `7fb37111-6d34-4181-95e8-dabdf4c89b86` | held | HELD | 3.1 |
| [86003259](86003259/README.md) | Friday's Station | Stateline | `92a1e00e-6b91-4329-8337-87756ea04104` | finished | PASS | 3.5 |
| [89000126](89000126/README.md) | Jensen, Arendt, House | Gardnerville | `03b32f41-b1b2-4bb5-9158-c896ccc5cde0` | held | HELD | 3.0 |
| [92000117](92000117/README.md) | Douglas County High School | Gardnerville | `c4653e2e-d883-4fa3-bdba-fd3bfa25a2b7` | held | HELD | 2.9 |

## Census refs without a sculpt script yet

- 00001639 Jobs Peak Ranch — status unmatched, held: nearest candidate 150m score 0
- 03000415 Gardnerville Branch Jail — status unmatched, held: nearest plausible 31m score 9, fails match rule
- 04000026 TAHOE (Shipwreck) — status unmatched, held: structure: tier S, never forced into a building footprint
- 100001620 Lampe, Wilhelm and William, Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 75001108 Genoa Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86002266 Douglas County Courthouse — status unmatched, held: NRHP point duplicates Minden Butter plant; no courthouse footprint in candidates
- 94001405 Jensen, Arendt, Jr., House — status unmatched, held: nearest 27.9m score 12.1 fails match rule
