# Clay County, North-Carolina — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-carolina-clay-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census refs: 3 · index entries: 3 · sculpt scripts: 1 · canonical packaged scripts/models: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 3, "finished": 0, "held": 1, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [75001250](75001250/README.md) | Clay County Courthouse | Hayesville | `615f8daf-703e-4274-b2da-91d9224b374b` | held | HELD | [{'label': 'Final', 'scores': '3/3.5/3.5/3.5/3.5 = 3.40'}] |

## Census refs without a sculpt script yet

- 100001461 Chatuge Hydroelectric Project — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83001840 Moore, John Covington, House — status unmatched, held: no defensible footprint: nearest candidate 19.5m score 20.5
