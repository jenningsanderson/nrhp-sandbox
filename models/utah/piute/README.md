# Piute County, Utah — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `utah-piute-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 0
- Index counts: `{"entries": 2, "finished": 0, "held": 2, "queued": 0, "unmatched": 0, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [71000844](71000844/README.md) | Piute County Courthouse | Junction | `6623b0a1-5b56-43f9-abda-52f454c954b2` | held | HELD | [{'label': 'Final', 'scores': '2/2/2/2/4 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/3/3/4/4 = 3.40'}] |
| [94000294](94000294/README.md) | Morrill, John and Ella, House | Junction | `d104b78e-ab6c-4a91-bd4f-405a3000f27f` | held | HELD | [{'label': 'Final', 'scores': '2/2/2/2/3 = 2.20'}, {'label': 'Re-Judge', 'scores': '3/2/3/4/3 = 3.00'}] |
