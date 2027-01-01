# Calhoun County, West-Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-calhoun-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 0
- Index counts: `{"entries": 2, "finished": 1, "held": 1, "queued": 0, "unmatched": 0, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100008819](100008819/README.md) | Calhoun County High School | Grantsville | `afe327fd-8917-4062-b360-1bf56036dc6c` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.0/3.0/3.5/3.0 = 3.20'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.0 = 3.40'}] |
| [82004315](82004315/README.md) | Alberts Chapel | Sand Ridge | `579004a2-9ab9-484e-a7e4-5b345ad8eb1c` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/2.5/3.0/4.0 = 3.20'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/4.0 = 3.60'}] |
