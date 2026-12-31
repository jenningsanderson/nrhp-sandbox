# Sanborn County, South-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `south-dakota-sanborn-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 3, "finished": 1, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02000024](02000024/README.md) | Woonsocket State Bank | Woonsocket | `bc2f9b25-cf21-4b15-a3e1-e0eeb7f3cdf4` | finished | PASS | 3.5 |
| [94000567](94000567/README.md) | St. Scholastica Catholic Church | Letcher | `b729ba79-f12c-4278-b777-ce11d01c6230` | held | HELD | [{'label': 'Judge table', 'scores': '3.5 / 3.5 / 3.0 / 3.0 / 2.5 / 3.10 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.0 / 4.0 / 3.5 / 3.5 / 2.5 / 3.50 (footprint/massing/roof/facade/identity/mean)'}] |
| [94000568](94000568/README.md) | St. Scholastica Rectory | Letcher | `b729ba79-f12c-4278-b777-ce11d01c6230` | held | HELD | [{'label': 'Judge table', 'scores': '3.0 / 3.5 / 3.0 / 3.5 / 2.5 / 3.10 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.5 / 3.5 / 3.5 / 3.5 / 2.5 / 3.30 (footprint/massing/roof/facade/identity/mean)'}] |

## Census refs without a sculpt script yet

- 93001310 South Dakota Dept. of Transportation Bridge No. 56-090-096 — status unmatched, held: structure: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
