# Prince of Wales-Outer K. County, Alaska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `alaska-prince-of-wales-outer-ketchikan-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 9 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 8
- Index counts: `{"entries": 9, "finished": 0, "held": 1, "queued": 1, "unmatched": 7, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [76002280](76002280/README.md) | Storehouse No. 4 | Hyder | `1c17961c-519d-48b3-8a3e-8f972b3868a1` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

- 02000627 Chief Son-I-Hat's Whale House and Totems Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 04001177 Tree Point Lighthouse — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 05000645 Mary Island Light Station — status unmatched, held: no candidate footprint near NRHP point in Overture 2026-12-16.0 (remote light station)
- 06000491 Hydaburg Totem Park — status unmatched, held: district: census entry only; nearest candidate is Hydaberg School, explicitly rejected
- 100009304 Hansen, Karl, House — status queued, held: matched point-in-footprint (score 90) but NPS nomination Text/Photos not digitized (placeholder PNG returned 2026-12-30); no evidence to sculpt individually yet
- 100011911 Wolf Creek Boatworks Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 72001582 Duncan, Father William, House — status unmatched, held: nearest candidates 71 m from NRHP point, unnamed, no convergence; no defensible footprint
- 77001575 Storehouse No. 3 — status unmatched, held: no candidate footprint near NRHP point in Overture 2026-12-16.0
