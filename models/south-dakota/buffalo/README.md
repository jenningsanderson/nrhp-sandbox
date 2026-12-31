# Buffalo County, South-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `south-dakota-buffalo-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 3, "finished": 0, "held": 1, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [99000206](99000206/README.md) | Bank of Buffalo County | Gann Valley | `b9e3f106-80c8-4fc7-b6db-0527747e0d9d` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 100002808 Long View Stock Farm — status unmatched, held: no Overture candidate within search radius
- 99000207 Duncan Church — status unmatched, held: no Overture candidate within search radius
