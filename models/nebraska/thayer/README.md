# Thayer County, Nebraska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `nebraska-thayer-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 0
- Index counts: `{"entries": 2, "finished": 1, "held": 1, "queued": 0, "unmatched": 0, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [73001077](73001077/README.md) | Dill, Richard E., House | Alexandria | `9295b768-23bf-4d48-9fd0-d5725d938b4e` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/2 = 3.0'}] |
| [92000473](92000473/README.md) | US Post Office--Hebron | Hebron | `4c6f28cc-daa4-4f04-b0e8-ed1d5443ddff` | finished | PASS | 3.8 |
