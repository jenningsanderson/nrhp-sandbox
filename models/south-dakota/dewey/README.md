# Dewey County, South-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `south-dakota-dewey-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 4, "finished": 0, "held": 1, "queued": 0, "unmatched": 3, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [98000445](98000445/README.md) | Drees Brothers General Merchandise | Timber Lake | `5d09e7ec-6f1b-4cd2-8d6e-8dcf20fb3031` | held | HELD | 3.0 |

## Census refs without a sculpt script yet

- 01001217 Forest City Bridge — status unmatched, held: structure: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 04000474 Dakota Club Library — status unmatched, held: no Overture candidate within search radius
- 95001468 Laurens Polygonal Hog House — status unmatched, held: top candidate score 0.0 at 287 m below match bar (score>=34 or <=25 m with road/name convergence); no defensible footprint
