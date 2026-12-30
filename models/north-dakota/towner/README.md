# Towner County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-towner-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 2, "finished": 0, "held": 1, "queued": 1, "unmatched": 0, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [85002996](85002996/README.md) | Towner County Courthouse | Cando | `ffa2e16c-be0d-46e1-9b7e-2adb22bdce0f` | held | HELD | 3.1 |

## Census refs without a sculpt script yet

- 100010912 Towner County Fairgrounds Pavilion — status queued, held: matched point-in-footprint 421.6m2 score 90 but NPS nomination Text/Photos not digitized (1965-byte placeholders returned 2026-12-30); no evidence to sculpt individually yet
