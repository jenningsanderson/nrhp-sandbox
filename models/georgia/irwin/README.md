# Irwin County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-irwin-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 3, "finished": 0, "held": 2, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [04001186](04001186/README.md) | Ocilla Public School | Ocilla | `2e7ec3d1-3673-49e1-98fd-614cfac70f88` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}] |
| [80001095](80001095/README.md) | Irwin County Courthouse | Ocilla | `e8fbe796-9f12-4077-a893-7382a1c5ae03` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}] |

## Census refs without a sculpt script yet

- 80001094 Davis, Jefferson, Capture Site — status unmatched, held: site: tier S, never forced into a building footprint
