# McPherson County, South-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `south-dakota-mcpherson-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 2, "finished": 1, "held": 0, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [86003020](86003020/README.md) | McPherson County Courthouse | Leola | `202e6752-186a-4fb1-96c1-b87e013265ca` | finished | HELD | [{'label': 'Judge table', 'scores': '3.5 / 3.5 / 3.0 / 3.5 / 4.5 / 3.60 (footprint/massing/roof/facade/identity/mean)'}] |

## Census refs without a sculpt script yet

- 86001476 Hoffman, Amos, House — status unmatched, held: no Overture candidate within search radius
