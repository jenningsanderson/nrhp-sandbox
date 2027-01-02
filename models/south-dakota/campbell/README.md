# Campbell County, South-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `south-dakota-campbell-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 2, "finished": 1, "held": 0, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [96001229](96001229/README.md) | Pollock Depot | Pollock | `5bc5b1f0-8c88-4b82-b6b7-5ed7517a276c` | finished | PASS | 3.5 |

## Census refs without a sculpt script yet

- 13000572 Wientjes Barn and Ranch Yard — status unmatched, held: top candidate score 0.0 at 281 m below match bar (score>=34 or <=25 m with road/name convergence); no defensible footprint
