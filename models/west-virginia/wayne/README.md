# Wayne County, West-Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-wayne-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 8, "finished": 2, "held": 1, "queued": 0, "unmatched": 5, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100001903](100001903/README.md) | Fort Gay High School | Fort Gay | `6b325ef3-36c2-482d-855e-63fd8830a7c3` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.5/3.5/3.5 = 3.40'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [100005826](100005826/README.md) | First Congregational Church of Ceredo | Ceredo | `119ff51f-4374-447f-8fb2-1cbfca2a1521` | finished | PASS | [{'label': 'Final', 'scores': '4.0/3.5/3.5/4.0/3.5 = 3.70'}] |
| [100008825](100008825/README.md) | Dunlow Norfolk & Western Railway Depot | Dunlow | `3937820c-c44c-46b2-9596-8e8744c64113` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.0/3.0/3.0/2.5 = 2.90'}, {'label': 'Final', 'scores': '3.5/3.0/3.5/3.5/3.0 = 3.30'}] |

## Census refs without a sculpt script yet

- 02001531 Camp Mad Anthony Wayne — status unmatched, held: no candidate footprint within 300m of NRHP point
- 100009543 Stark, Henry and Julia Hoard, House — status unmatched, held: no defensible footprint: nearest candidate 27.9m score 12.1
- 100010185 Wayne County World War I Memorial — status unmatched, held: object: tier S, never forced into a building footprint
- 83003254 Ramsdell, Z. D., House — status unmatched, held: no defensible footprint: nearest candidate 11.1m score 28.9
- 89000180 Miller, Joseph S., House — status unmatched, held: no defensible footprint: nearest candidate 33.8m score 6.2
