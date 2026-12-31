# Lincoln County, West-Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-lincoln-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 2, "finished": 1, "held": 0, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [15000842](15000842/README.md) | Lincoln National Bank | Hamlin | `611f26c8-c3ad-4ed4-b062-89b43f4972e1` | finished | PASS | [{'label': 'Final', 'scores': '4.0/3.5/3.5/3.5/4.0 = 3.70'}] |

## Census refs without a sculpt script yet

- 80004029 Holley Hills Estate — status unmatched, held: no defensible footprint: nearest candidate 105.2m score 0.0
