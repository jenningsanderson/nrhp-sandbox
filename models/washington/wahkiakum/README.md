# Wahkiakum County, Washington — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `washington-wahkiakum-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 6, "finished": 3, "held": 0, "queued": 0, "unmatched": 3, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100010342](100010342/README.md) | Hansen, Julia Butler, House | Cathlamet | `caf10cd9-21c1-485d-8898-a5d8ed4e3887` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 2.5, openings/bays 2.5, features 2.5, materials/color 2.5, footprint fit 3.0 (mean 2.6)'}, {'label': 'Final', 'scores': 'massing/roof 2.5, openings/bays 2.5, features 2.5, materials/color 2.5, footprint fit 3.0 (mean 2.6)'}] |
| [73001893](73001893/README.md) | Pioneer Church | Cathlamet | `854a2d38-3578-4500-a762-47223388695b` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.0 (mean 3.4)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.0 (mean 3.4)'}] |
| [74001983](74001983/README.md) | Deep River Pioneer Lutheran Church | Deep River | `c5345629-22d6-4f5f-a684-e4d965160b51` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 2.5 (mean 3.3)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 2.5 (mean 3.3)'}] |

## Census refs without a sculpt script yet

- 71000880  — status unmatched, held: —
- 76001923  — status unmatched, held: —
- 78002783  — status unmatched, held: —
