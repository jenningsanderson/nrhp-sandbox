# Arthur County, Nebraska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `nebraska-arthur-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 2, "finished": 1, "held": 0, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [79001434](79001434/README.md) | Pilgrim Holiness Church | Arthur | `a4ae5c65-b59e-4558-bff6-d1f744051ca4` | finished | PASS | 4.0 |

## Census refs without a sculpt script yet

- 89002241 First Arthur County Courthouse and Jail — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
