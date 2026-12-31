# Sevier County, Utah — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `utah-sevier-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 20 · sculpt scripts: 17 · packages built: 17 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 20, "finished": 0, "held": 17, "queued": 0, "unmatched": 3, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [76001836](76001836/README.md) | Redmond Town Hall | Redmond | `3db5cfdd-1110-40de-b861-9fb4cca65d2d` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/3 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/2/3/3/3 = 2.80'}] |
| [78002692](78002692/README.md) | Elsinore White Rock Schoolhouse | Elsinore | `1899b86a-0ca2-4652-92c9-3e1135a1e915` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/3 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/2/2/3/3 = 2.60'}] |
| [80003959](80003959/README.md) | Elsinore Sugar Factory | Elsinore | `4ece5e70-6c3f-4753-b383-70038301a72b` | held | HELD | [{'label': 'Final', 'scores': '2/2/2/2/2 = 2.00'}, {'label': 'Re-Judge', 'scores': '4/3/3/4/2 = 3.20'}] |
| [80003960](80003960/README.md) | Glenwood Cooperative Store | Glenwood | `5037269d-93e4-41a5-85c8-70ec620fa64d` | held | HELD | [{'label': 'Final', 'scores': '2/2/2/3/3 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [80003961](80003961/README.md) | Wall, Joseph, Gristmill | Glenwood | `3718e0b7-ddb9-4bdf-b30f-04d46cb62484` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/3/4 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/2/2/3/4 = 2.80'}] |
| [80003963](80003963/README.md) | Monroe Presbyterian Church | Monroe | `147358cd-d484-45a0-ab03-a631915850e7` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/3/3 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [80003964](80003964/README.md) | Redmond Hotel | Redmond | `1ef7ce16-effe-4247-87ef-96bbc8c26b5a` | held | HELD | [{'label': 'Final', 'scores': '2/2/2/3/2 = 2.20'}, {'label': 'Re-Judge', 'scores': '2/2/2/3/2 = 2.20'}] |
| [80003966](80003966/README.md) | Salina Hospital | Salina | `5d1bfebd-ea70-4607-bc17-8c4ffedb5268` | held | HELD | [{'label': 'Final', 'scores': '2/2/2/2/3 = 2.20'}, {'label': 'Re-Judge', 'scores': '3/2/3/3/2 = 2.60'}] |
| [80003967](80003967/README.md) | Salina Presbyterian Church | Salina | `51e92740-069e-48c6-b1af-1fecd082a855` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/3 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [80003969](80003969/README.md) | Sevier Ward Church | Sevier | `e0f59a5e-ec43-4560-be09-4f322db234ad` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/3 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/2/3/3/3 = 2.80'}] |
| [82001757](82001757/README.md) | Johnson, Martin, House | Glenwood | `0e9ce1ed-9de4-4d81-8992-03223efd8363` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/3/4 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/4 = 3.20'}] |
| [82001758](82001758/README.md) | Simonsen, Soren, House | Monroe | `fd58a64a-d994-46c4-bf98-f99d3833ccc7` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/2/3 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [84000153](84000153/README.md) | Richfield Carnegie Library | Richfield | `8362fa0c-4752-4415-a138-9f0ff6f7e888` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2/4 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/4 = 3.20'}] |
| [85000814](85000814/README.md) | Monroe City Hall | Monroe | `076ff7c9-0c2e-48ef-ba16-af1fc48d9947` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/4 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/2/2/4/4 = 3.00'}] |
| [86000742](86000742/README.md) | Salina Municipal Building and Library | Salina | `1a92af3c-66b7-4d3b-87d2-46dfcc9f19c3` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/2/4 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/4 = 3.20'}] |
| [89001999](89001999/README.md) | US Post Office--Richfield Main | Richfield | `7bc80b6d-13c1-4c41-a80b-6c75d7a266b4` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/2/4 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/4 = 3.20'}] |
| [94000037](94000037/README.md) | Peterson--Burr House | Salina | `866f0f87-e52a-45e2-8ff1-a50d4f8ee036` | held | HELD | [{'label': 'Final', 'scores': '2/3/2/2/4 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/2/2/3/4 = 2.80'}] |

## Census refs without a sculpt script yet

- 77001318 Parker, Joseph William, Farm — status unmatched, held: Farm complex of 7 contributing buildings; nearest candidate 38.7m is a small outbuilding (67.4m2), stone-home-sized candidate 169.3m2 is 101.3m away with score 0 and no address/size convergence proof; no defensible single footprint.
- 78002693 Jenson, Jens Larson, Lime Kiln — status unmatched, held: Structure (lime kiln), not a building record; nearest candidate 541.8m. Not sculpted in building tranche.
- 80003965 Young Block — status unmatched, held: Point-in candidate e15788ff is a merged 2183.7m2 31.9x70.1m Main St block row including neighbouring commercial buildings, far larger than the two-story Young Block with corner tower in nomination/photos; no separate defensible footprint among candidates.
