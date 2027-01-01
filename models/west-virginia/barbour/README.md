# Barbour County, West-Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-barbour-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 13 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 8
- Index counts: `{"entries": 13, "finished": 4, "held": 1, "queued": 0, "unmatched": 8, "publishableRefs": 4}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [05001348](05001348/README.md) | Wilmoth, Bernard E., House | Belington | `a029325c-271e-4474-8eee-7c53ca0655c5` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.5/3.0/3.5/3.5 = 3.30'}, {'label': 'Final', 'scores': '3.5/3.5/3.0/3.5/3.5 = 3.40'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [100003667](100003667/README.md) | Golden Rule, The | Belington | `50414702-b6bb-4d2e-8ec4-4afc1d836336` | held | HELD | [{'label': 'Final', 'scores': '2.5/3.0/2.5/3.0/2.0 = 2.60'}, {'label': 'Final', 'scores': '3.5/3.5/3.0/3.5/3.0 = 3.30'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.0 = 3.40'}] |
| [100012522](100012522/README.md) | Citizens National Bank of Belington | Belington | `c2af8cb1-4a90-49fe-a08b-94af5d0596a8` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.0/3.5/4.0 = 3.40'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/4.0 = 3.60'}] |
| [80004014](80004014/README.md) | Barbour County Courthouse | Philippi | `68471ba1-79e4-4883-81c5-c65f9be20b6b` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.5/3.5/3.5 = 3.40'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [84003464](84003464/README.md) | Peck-Crim-Chesser House | Philippi | `551df5fd-1a74-4be0-a0d8-c6f9bed145ab` | finished | PASS | [{'label': 'Final', 'scores': '3.0/2.5/3.0/3.5/2.5 = 2.90'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.0 = 3.40'}, {'label': 'Final', 'scores': '3.5/3.5/4.0/3.5/3.0 = 3.60'}] |

## Census refs without a sculpt script yet

- 100009138 Valley Furnace — status unmatched, held: site: tier S, never forced into a building footprint
- 72001284 Philippi Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 81000595 Carrolton Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 84003462 Crim, J. N. B., House — status unmatched, held: no defensible footprint: nearest candidate 7.7m score 32.3
- 86001082 Philippi B & O Railroad Station — status unmatched, held: no defensible footprint: nearest candidate 36.8m score 3.2
- 89002317 Whitescarver Hall — status unmatched, held: no defensible footprint: nearest candidate 438.4m score 0.0
- 90001241 Philippi Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 95000419 Adaland — status unmatched, held: no candidate footprint within 300m of NRHP point
