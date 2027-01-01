# Mineral County, West-Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-mineral-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 11 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 7
- Index counts: `{"entries": 11, "finished": 4, "held": 0, "queued": 0, "unmatched": 7, "publishableRefs": 4}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02000900](02000900/README.md) | Carskadon, Thomas R., House | Keyser | `d5fa1f5b-c58b-427a-8f69-a970b9ccc9ff` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.0/4.0/3.0 = 3.40'}, {'label': 'Final', 'scores': '4.0/4.0/3.5/4.0/3.0 = 3.70'}] |
| [06000655](06000655/README.md) | Travelers Rest | Burlington | `b5ab58e6-f2dd-452e-9667-aabaabe22335` | finished | PASS | [{'label': 'Final', 'scores': '4.0/3.5/3.0/3.5/3.5 = 3.50'}] |
| [08001239](08001239/README.md) | Davis, Henry Glassaway, House | Piedmont | `d7644e64-9707-4fe9-bd45-e5b4d70a3170` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.0/3.0/3.5 = 3.20'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.0/3.5 = 3.40'}, {'label': 'Final', 'scores': '3.5/3.5/4.0/3.0/3.5 = 3.50'}] |
| [70000657](70000657/README.md) | Fort Ashby | Fort Ashby | `f58c80d7-773a-4614-baad-d74d1c16fba6` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.0/3.5/3.5 = 3.30'}, {'label': 'Final', 'scores': '4.0/3.5/3.5/3.5/3.0 = 3.50'}] |

## Census refs without a sculpt script yet

- 00000776 Stewart's Tavern — status unmatched, held: no defensible footprint: nearest candidate 133.3m score 15.0
- 05001005 Mineral County Courthouse — status unmatched, held: no defensible footprint: nearest candidate 7.4m score 32.6
- 79002592 Vandiver-Trout-Clause House — status unmatched, held: no defensible footprint: nearest candidate 6.4m score 33.6
- 87000487 Carskadon House — status unmatched, held: no defensible footprint: nearest candidate 327.1m score 0.0
- 92001631 Fairview — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92001660 Burlington Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 96001569 Fort Hill — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
