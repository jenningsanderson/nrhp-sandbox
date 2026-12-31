# Lyman County, South-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `south-dakota-lyman-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 2, "finished": 0, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [78002562](78002562/README.md) | Vernon, Edgar, House | Presho | `d64cb54a-71e8-4293-a01c-4e2cac20993c` | held | HELD | [{'label': 'Judge table', 'scores': '3.5 / 3.5 / 3.5 / 3.5 / 2.0 / 3.20 (footprint/massing/roof/facade/identity/mean)'}] |

## Census refs without a sculpt script yet

- 14000032 Iron Nation's Gravesite — status unmatched, held: site: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
