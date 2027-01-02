# Todd County, South-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `south-dakota-todd-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 4, "finished": 0, "held": 1, "queued": 0, "unmatched": 3, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [80003734](80003734/README.md) | Rosebud Hotel | Rosebud | `e3870120-e79c-4854-b218-9a7430fdeaab` | held | HELD | [{'label': 'Judge table', 'scores': '3.5 / 3.5 / 3.5 / 3.0 / 2.5 / 3.20 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.5 / 3.5 / 3.5 / 3.5 / 2.5 / 3.30 (footprint/massing/roof/facade/identity/mean)'}] |

## Census refs without a sculpt script yet

- 100005331 He Dog Consolidated School — status unmatched, held: no Overture candidate within search radius
- 75001723 St. Francis Mission — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80003735 Spotted Tail Gravesite — status unmatched, held: site: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
