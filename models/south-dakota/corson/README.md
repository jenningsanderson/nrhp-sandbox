# Corson County, South-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `south-dakota-corson-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 4, "finished": 0, "held": 1, "queued": 0, "unmatched": 3, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [89000832](89000832/README.md) | Harding Schoolhouse | Trail City | `f7390e64-ec3c-4305-a8e7-458056f562fa` | held | HELD | 3.0 |

## Census refs without a sculpt script yet

- 06001008 Sitting Bull Monument — status unmatched, held: object: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 93001279 South Dakota Dept. of Transportation Bridge No. 16-570-054 — status unmatched, held: structure: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 95000817 Holy Spirit Chapel — status unmatched, held: top candidate score 0.0 at 139 m below match bar (score>=34 or <=25 m with road/name convergence); no defensible footprint
