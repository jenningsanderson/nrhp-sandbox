# Slope County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-slope-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 3, "finished": 0, "held": 2, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [85001491](85001491/README.md) | H-T Ranch | Amidon | `a30b6c81-89a4-43dd-8720-7dc933a75b81` | held | HELD | 3.0 |
| [85002994](85002994/README.md) | Original Slope County Courthouse | Amidon | `5b726d32-a2de-4baa-bec5-da1b89e2557f` | held | HELD | 3.1 |

## Census refs without a sculpt script yet

- 77001029 Mystic Theatre — status unmatched, held: no defensible footprint: nd-matches candidates 277.8m+ score 0; local nearest 43.1m/58.5m2 vs documented 26x76ft (183.6m2) theatre, shape candidates >145m with no name/address convergence
