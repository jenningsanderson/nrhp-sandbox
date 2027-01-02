# Hand County, South-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `south-dakota-hand-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 6, "finished": 2, "held": 0, "queued": 0, "unmatched": 4, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [07001211](07001211/README.md) | Jones, Mack, House | Miller | `0aa2b895-9665-4c93-96ff-b73854164c54` | finished | PASS | 3.7 |
| [100001400](100001400/README.md) | McWhorter, Port and Helen, House | Miller | `ae0a9c69-27f4-4c44-abfa-956d8fdf4e7b` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 82003928 St. Mary's Church, School and Convent — status unmatched, held: no Overture candidate within search radius
- 88001314 Miller Ree Creek Bridge — status unmatched, held: structure: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 93001293 South Dakota Dept. of Transportation Bridge No. 30-257-400 — status unmatched, held: structure: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94000193 Hand County Courthouse and Jail — status unmatched, held: top candidate score 0.0 at 294 m below match bar (score>=34 or <=25 m with road/name convergence); no defensible footprint
