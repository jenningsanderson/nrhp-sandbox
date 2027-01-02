# Yadkin County, North-Carolina — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-carolina-yadkin-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census refs: 7 · index entries: 7 · sculpt scripts: 3 · canonical packaged scripts/models: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 7, "finished": 2, "held": 1, "queued": 0, "unmatched": 4, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [88001113](88001113/README.md) | Second Yadkin County Jail | Yadkinville | `212a698f-6b74-4b6f-be16-e159869a3e9a` | finished | PASS | 3.5 |
| [93001543](93001543/README.md) | Davis Brothers Store | East Bend | `b370338f-8fb2-45db-9a33-3805ed15f85c` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4/4/3.5/4.5 = 3.9'}] |
| [97000474](97000474/README.md) | Durrett--Jarratt House | Enon | `8131bd5e-d46a-41e0-b811-7f3d64f03fce` | held | HELD | 2.7 |

## Census refs without a sculpt script yet

- 05000269 Morse and Wade Building — status unmatched, held: Morse and Wade Building reported demolished/torn down in 2006 (Winston-Salem Journal via secondary sources); nearest candidate 70262987 score 32.9 dist 7.1m cannot be sculpted as the historic building
- 70000483 Richmond Hill Law School — status unmatched, held: no Overture candidates in matches extract for NRHP point
- 79001766 Glenwood — status unmatched, held: no Overture candidates in matches extract for NRHP point
- 82003534 White House — status unmatched, held: no Overture candidates in matches extract for NRHP point
