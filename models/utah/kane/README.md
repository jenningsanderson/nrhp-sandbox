# Kane County, Utah — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `utah-kane-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 13 · sculpt scripts: 11 · packages built: 11 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 13, "finished": 0, "held": 11, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000314](01000314/README.md) | Stewart--Woolley House | Kanab | `6c39e3d0-d228-4cc9-89bb-4b26022ae982` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/4/4 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/4/4 = 3.40'}] |
| [01000315](01000315/README.md) | Johnson, William Derby, Jr., House | Kanab | `1efe5e75-b9cf-430c-90f0-5310e6a2106f` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/3/2 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2 = 2.80'}] |
| [01000316](01000316/README.md) | Rider--Pugh House | Kanab | `e6558962-49ee-4680-985b-de61351cd216` | held | HELD | [{'label': 'Final', 'scores': '2/1/2/2/2 = 1.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2 = 2.80'}] |
| [01001450](01001450/README.md) | Dixon, Maynard, and Edith Hamlin House and Studio | Mt. Carmel | `c8e8f189-5e20-4fc9-aea0-898cc6060a73` | held | HELD | [{'label': 'Final', 'scores': '4/2/2/2/2 = 2.40'}, {'label': 'Re-Judge', 'scores': '4/3/3/3/2 = 3.00'}] |
| [02001734](02001734/README.md) | Parry Lodge | Kanab | `a515700d-158d-4b5c-9a46-8af13ea482c8` | held | HELD | [{'label': 'Final', 'scores': '2/2/2/3/2 = 2.20'}, {'label': 'Re-Judge', 'scores': '2/3/2/3/2 = 2.40'}] |
| [03000152](03000152/README.md) | Kanab Hotel and Cafe | Kanab | `12c17521-8cb2-462a-9931-627dad3953cc` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/3/3 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [03000153](03000153/README.md) | Kanab (Union Pacific) Lodge | Kanab | `71042395-86b4-4523-80c9-a13f5064582a` | held | HELD | [{'label': 'Final', 'scores': '2/2/2/3/2 = 2.20'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2 = 2.80'}] |
| [10001175](10001175/README.md) | Kanab Post Office | Kanab | `4a37528b-ac30-4d42-affe-faeb4bdc16a1` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/3/4 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/2/3/3/4 = 3.00'}] |
| [75001811](75001811/README.md) | Bowman-Chamberlain House | Kanab | `5413c446-f439-4701-85be-7b66dc5ad41c` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/3/3 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/3/2/3/3 = 2.80'}] |
| [87002061](87002061/README.md) | Mt. Carmel School and Church | Mt. Carmel | `d56d21bf-0dd0-4849-812d-d7dc461f7c31` | held | HELD | [{'label': 'Final', 'scores': '2/1/2/3/4 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/4 = 3.20'}] |
| [95001067](95001067/README.md) | Kanab Library | Kanab | `00454624-e447-4e70-86b8-ca992ac1fbde` | held | HELD | [{'label': 'Final', 'scores': '3/2/1/3/3 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |

## Census refs without a sculpt script yet

- 75000165 Hole-In-The-Rock — status unmatched, held: site: tier S, never forced into a building footprint
- 85000807 Valley School — status unmatched, held: Demolished/replaced: Utah SHPO delisting request 2025-10-30 (demolished), removed from NRHP 2025-12-29; nearest candidate 52.2 m is small structure, large SE candidate is replacement school complex.
