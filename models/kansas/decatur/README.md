# Decatur County, Kansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `kansas-decatur-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 2, "finished": 1, "held": 0, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [94001418](94001418/README.md) | Bank of Oberlin | Oberlin | `bfad9078-fc3b-44cf-93bb-40eee696e1d1` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4/3.5/4/3 = 3.60'}] |

## Census refs without a sculpt script yet

- 14000114 Norcatur City Hall — status unmatched, held: no candidate within 100m; nearest 122m, point likely offset, cannot identify 40x43.5ft city hall
