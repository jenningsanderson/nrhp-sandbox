# Brantley County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-brantley-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 2, "finished": 0, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [95000712](95000712/README.md) | Brantley County Courthouse | Nahunta | `e7f8aea9-8b2f-4d76-aa2e-9e5afcaadb42` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/4 = 3.4'}] |

## Census refs without a sculpt script yet

- 82002386 Mumford, Sylvester, House — status unmatched, held: nearest candidate 303m
