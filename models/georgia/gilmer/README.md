# Gilmer County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-gilmer-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 0
- Index counts: `{"entries": 2, "finished": 0, "held": 2, "queued": 0, "unmatched": 0, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000383](01000383/README.md) | Cartecay Methodist Church and Cemetery | Ellijay | `c85a8664-87ea-48c0-94fb-1feb8a04d610` | held | PASS | [{'label': 'Final', 'scores': '4/4/4/4/3 = 3.80'}] |
| [80001081](80001081/README.md) | Gilmer County Courthouse | Ellijay | `f5de05da-a601-4478-91c0-8a53d94997f6` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
