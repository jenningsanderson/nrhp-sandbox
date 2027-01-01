# Webster County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-webster-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 3, "finished": 2, "held": 0, "queued": 0, "unmatched": 1, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000152](00000152/README.md) | Webster County Jails | Preston | `3cf94b8c-833f-4d9c-b530-3e8d5b05e001` | finished | PASS | 3.6 |
| [80001262](80001262/README.md) | Webster County Courthouse | Preston | `7bfac1ab-79fb-4961-83d5-86c60b48c493` | finished | PASS | 4.0 |

## Census refs without a sculpt script yet

- 09000752 Boyd Mill Place — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
