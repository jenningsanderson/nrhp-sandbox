# Chattahoochee County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-chattahoochee-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 0
- Index counts: `{"entries": 3, "finished": 0, "held": 3, "queued": 0, "unmatched": 0, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [11000184](11000184/README.md) | Cusseta Industrial High School | Cusseta | `d59cfe58-2227-4b0d-8e95-8e15481e2585` | held | HELD | [{'label': 'Final', 'scores': '4/2/3/3/2 = 2.8'}] |
| [71000272](71000272/README.md) | Riverside | Fort Benning | `ee083de4-8354-4aba-abf3-7acf48d8b2bb` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/4/3 = 3.4'}] |
| [86000368](86000368/README.md) | Chatahoochee County Jail | Cusseta | `3cd1ed61-8146-4c9a-8731-0ffb0f190fb4` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/3/2 = 2.6'}] |
