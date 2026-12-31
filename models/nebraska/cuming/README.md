# Cuming County, Nebraska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `nebraska-cuming-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 3, "finished": 0, "held": 2, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [09000904](09000904/README.md) | West Point City Auditorium | West Point | `c496c7cf-194c-4503-b558-3b90c04f5bf9` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/3 = 3.2'}] |
| [70000369](70000369/README.md) | Neihardt, John G., Study | Bancroft | `86681704-4830-4a64-87d6-a5072e6112f9` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/4/2 = 3.4'}] |

## Census refs without a sculpt script yet

- 92000743 Rattlesnake Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
