# Grant County, Nebraska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `nebraska-grant-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 2, "finished": 1, "held": 0, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [76001132](76001132/README.md) | Hotel DeFair | Hyannis | `24d86e4b-06fc-4cfe-9e02-a95dafbe315e` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 100006795 Abbott Ranch Headquarters — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
