# Hoke County, North-Carolina — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-carolina-hoke-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census refs: 4 · index entries: 4 · sculpt scripts: 2 · canonical packaged scripts/models: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 4, "finished": 0, "held": 2, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [76001329](76001329/README.md) | Puppy Creek Plantation | Rockfish | `49d1a164-7aab-428c-bdfc-27f5d0482883` | held | HELD | 3.1 |
| [79001725](79001725/README.md) | Hoke County Courthouse | Raeford | `f309d95c-736a-44a0-990f-b42498cd1526` | held | HELD | 3.0 |

## Census refs without a sculpt script yet

- 06000690 Raeford Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74001353 Long Street Church — status unmatched, held: no candidate footprint within 300m of NRHP point
