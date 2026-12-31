# Covington County, Mississippi — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `mississippi-covington-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 2 · census refs without sculpt: 1
- Index counts: `{"entries": 3, "finished": 0, "held": 2, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100003344](100003344/README.md) | Carver Central High School | Collins | `57b7f573-d181-4439-be9c-9fa6b8787fe6` | held | HELD | 2.8 |
| [91001894](91001894/README.md) | Covington County Courthouse | Collins | `2f3a3d2a-fec7-4037-8c51-0b5f568ef903` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

- 100004507 Mount Olive Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
