# Cheyenne County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-cheyenne-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 2 · census refs without sculpt: 0
- Index counts: `{"entries": 2, "finished": 1, "held": 1, "queued": 0, "unmatched": 0, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [88000758](88000758/README.md) | Cheyenne County Jail | Cheyenne Wells | `0c273114-2bdf-41c8-bc91-840a2805faaf` | held | HELD | 2.7 |
| [89000997](89000997/README.md) | Cheyenne County Courthouse | Cheyenne Wells | `cfb4d3fc-0735-4ebd-9ac8-2e237ab7c2de` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

