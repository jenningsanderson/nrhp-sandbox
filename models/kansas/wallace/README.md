# Wallace County, Kansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `kansas-wallace-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 0
- Index counts: `{"entries": 2, "finished": 1, "held": 1, "queued": 0, "unmatched": 0, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000406](01000406/README.md) | Clark--Robidoux House | Wallace | `670ec3ff-f979-440b-9817-aad658a6cd0d` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/3/3 = 3.20'}] |
| [72000528](72000528/README.md) | Pond Creek Station | Wallace | `8f770a6f-e478-48f1-807d-a82c841180f9` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
