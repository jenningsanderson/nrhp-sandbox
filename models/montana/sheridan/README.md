# Sheridan County, Montana — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `montana-sheridan-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 4, "finished": 2, "held": 2, "queued": 0, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [93001144](93001144/README.md) | Outlook Depot | Outlook | `5b038b93-1659-48cf-a021-5812f93dc8d7` | finished | finished | — |
| [93001145](93001145/README.md) | Rocky Valley Lutheran Church | Dooley | `7cac015b-0bba-433f-9015-497d60c61476` | finished | finished | — |

## Census refs without a sculpt script yet

- 93001146  — status held, held: No defensible footprint in latest Overture 2026-12-16.0: only 2 ML buildings in 1km envelope, nearest 57d06dc0 664m N 41.6m2, none matches farmhouse/barn/outbuilding complex layout. Held unmatched census entry, no model file.
- 93001147  — status held, held: No defensible footprint in latest Overture 2026-12-16.0: nearest building 418m W, 59 Thornwood Road farmstead cluster 477-534m W none matches 26x18ft + 8x14ft wing L-plan school. Held unmatched census entry, no model file.
