# Upshur County, West-Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-upshur-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 7, "finished": 0, "held": 4, "queued": 0, "unmatched": 3, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [74002020](74002020/README.md) | French Creek Presbyterian Church | French Creek | `d4935c55-1afd-45ff-874c-567db5bdd919` | held | HELD | [{'label': 'Final', 'scores': '2.5/3.5/2.0/3.5/3.0 = 2.90'}, {'label': 'Final', 'scores': '3.0/3.0/3.0/3.5/3.0 = 3.10'}] |
| [83003253](83003253/README.md) | Agnes Howard Hall | Buckhannon | `13347163-8024-4f46-8838-875405d461b0` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.0/2.5/3.5/3.0 = 3.00'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.0 = 3.40'}] |
| [92000898](92000898/README.md) | Southern Methodist Church Building | Buckhannon | `f03acd41-026a-40c8-a22c-ef7c594e31b9` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.0/3.0/3.5/3.0 = 3.20'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.0 = 3.40'}] |
| [93000619](93000619/README.md) | Post, William, Mansion | Buckhannon | `b0ec72c6-4ff5-4794-8db4-94136c55e917` | held | HELD | [{'label': 'Final', 'scores': '3.0/2.5/3.0/3.5/2.5 = 2.90'}, {'label': 'Final', 'scores': '3.5/3.0/3.5/3.5/2.5 = 3.20'}] |

## Census refs without a sculpt script yet

- 09001196 Downtown Buckhannon Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 12000225 Buckhannon Central Residential Historical District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97001414 Fidler's Mill — status unmatched, held: no defensible footprint: nearest candidate 372.2m score 0.0
