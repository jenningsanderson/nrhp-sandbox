# Rich County, Utah — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `utah-rich-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 0
- Index counts: `{"entries": 2, "finished": 0, "held": 2, "queued": 0, "unmatched": 0, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00001586](00001586/README.md) | Woodruff Stake House | Woodruff | `ec24c179-096d-453a-96de-0a7136fe39ad` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/2/3 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/3/3/4/3 = 3.20'}] |
| [86000724](86000724/README.md) | Randolph Tabernacle | Randolph | `3648ceee-42ea-4c2c-8c8d-94d69d15a0e6` | held | HELD | [{'label': 'Final', 'scores': '1/2/2/2/1 = 1.60'}, {'label': 'Re-Judge', 'scores': '2/2/2/3/1 = 2.00'}] |
