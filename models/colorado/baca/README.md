# Baca County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-baca-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 2 · census refs without sculpt: 1
- Index counts: `{"entries": 3, "finished": 1, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [09001119](09001119/README.md) | Two Buttes Gymnasium | Two Buttes | `a960ecb2-687a-4638-8760-376005d58556` | held | HELD | 3.4 |
| [96000272](96000272/README.md) | Stonington First Methodist--Episcopal Church | Stonington | `597ac87d-b227-4845-b548-ae55d4e1d022` | finished | PASS | 3.8 |

## Census refs without a sculpt script yet

- 77000363 Springfield Schoolhouse — status unmatched, held: no candidate footprint within 300m of NRHP point
