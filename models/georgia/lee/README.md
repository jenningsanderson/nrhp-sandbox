# Lee County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-lee-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 0
- Index counts: `{"entries": 3, "finished": 1, "held": 2, "queued": 0, "unmatched": 0, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [05001595](05001595/README.md) | Leesburg High School | Leesburg | `5dc5ad73-0112-4a91-aced-1a7a49d0745c` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/3 = 3.20'}] |
| [08000395](08000395/README.md) | Leesburg Depot | Leesburg | `dfaa94fc-7720-472e-af78-684e7f26fc93` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/4/4 = 3.60'}] |
| [80001104](80001104/README.md) | Lee County Courthouse | Leesburg | `afd7b456-de9d-47f9-bc9f-d2c35dfacca7` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
