# Dawson County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-dawson-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 0
- Index counts: `{"entries": 3, "finished": 0, "held": 3, "queued": 0, "unmatched": 0, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [09000268](09000268/README.md) | Gilleland, Boyd and Sallie, House | Dawsonville | `63b76986-3f28-4916-af35-54e0d761cfc6` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/3/3 = 2.80'}] |
| [80001010](80001010/README.md) | Dawson County Courthouse | Dawsonville | `0dabae64-604b-4652-831d-ecbc4d78878e` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/4 = 3.40'}] |
| [85002083](85002083/README.md) | Dawson Couty Jail | Dawsonville | `36b3c652-c1ea-4757-be59-46c5b80a3113` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}] |
