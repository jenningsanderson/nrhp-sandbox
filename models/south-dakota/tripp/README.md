# Tripp County, South-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `south-dakota-tripp-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 5, "finished": 0, "held": 1, "queued": 0, "unmatched": 4, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [10000952](10000952/README.md) | Wewela Hall | Wewela | `78cfa32b-e4dd-46e5-a286-e7b6bf6aa8c2` | held | HELD | [{'label': 'Judge table', 'scores': '3.0 / 3.5 / 2.5 / 3.5 / 2.0 / 2.90 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.5 / 3.5 / 3.5 / 3.5 / 2.0 / 3.20 (footprint/massing/roof/facade/identity/mean)'}] |

## Census refs without a sculpt script yet

- 03001533 Manthey Barn — status unmatched, held: no Overture candidate within search radius
- 09000947 Tripp County Veteran's Memorial — status unmatched, held: object: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83003020 Barnum, E. G., House — status unmatched, held: top candidate score 0.0 at 195 m below match bar (score>=34 or <=25 m with road/name convergence); no defensible footprint
- 93001321 South Dakota Dept. of Transportation Bridge No. 62-220-512 — status unmatched, held: structure: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
