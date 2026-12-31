# Sully County, South-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `south-dakota-sully-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 3, "finished": 0, "held": 2, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000414](01000414/README.md) | Sully County Courthouse | Onida | `ef812c78-c010-4bed-becf-ceafde045851` | held | HELD | [{'label': 'Judge table', 'scores': '3.5 / 3.5 / 3.0 / 4.0 / 2.5 / 3.30 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.0 / 3.5 / 4.0 / 4.0 / 2.5 / 3.60 (footprint/massing/roof/facade/identity/mean)'}] |
| [93000784](93000784/README.md) | Snyder, L. E., House | Onida | `d5973ebb-0a13-4769-8d44-fc1d48bea025` | held | HELD | [{'label': 'Judge table', 'scores': '3.0 / 3.5 / 3.0 / 4.0 / 2.5 / 3.20 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.5 / 3.5 / 3.5 / 4.0 / 2.5 / 3.40 (footprint/massing/roof/facade/identity/mean)'}] |

## Census refs without a sculpt script yet

- 92001853 Goosen, Jacob D., Barn — status unmatched, held: top candidate score 0.0 at 187 m below match bar (score>=34 or <=25 m with road/name convergence); no defensible footprint
