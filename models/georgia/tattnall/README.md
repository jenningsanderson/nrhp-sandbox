# Tattnall County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-tattnall-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 0
- Index counts: `{"entries": 3, "finished": 0, "held": 3, "queued": 0, "unmatched": 0, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000305](01000305/README.md) | Smith--Nelson Hotel | Reidsville | `033a559e-721c-4ce5-a6e7-6bafd2a6584e` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/3/2 = 3.00'}] |
| [03000199](03000199/README.md) | Glennwanis Hotel | Glennville | `340e942b-fe16-4eb8-a9fe-7454eaf47a90` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/3 = 3.20'}] |
| [82002481](82002481/README.md) | Alexander Hotel | Reidsville | `ab266c30-0c53-4e8b-bfc8-7a45e799ef54` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
