# Madison County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-madison-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 0
- Index counts: `{"entries": 3, "finished": 0, "held": 3, "queued": 0, "unmatched": 0, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [74000745](74000745/README.md) | Rexburg Stake Tabernacle | Rexburg | `ac81f0b9-5b5c-47ff-b638-7c49369fd86b` | held | HELD | [{'label': 'Final', 'scores': '2/2/3/3/3 = 2.6'}, {'label': 'Final', 'scores': '3/3/3.5/3.5/2.5 = 3.10'}] |
| [87001587](87001587/README.md) | Madison County Courthouse | Rexburg | `16f4fdf8-9ba8-4ff0-9436-d9933a70d6db` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.0'}, {'label': 'Final', 'scores': '3/3/3/3/2.5 = 2.90'}] |
| [89000329](89000329/README.md) | Spori, Jacob, Building | Rexburg | `a4a812b9-3ac0-46a8-9a94-bfb31b6530ef` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/4 = 3.0'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3/3.5 = 3.40'}] |
