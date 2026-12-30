# Garfield County, Washington — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `washington-garfield-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 3, "finished": 1, "held": 0, "queued": 0, "unmatched": 2, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [74001951](74001951/README.md) | Garfield County Courthouse | Pomeroy | `f14c5186-0e61-45ed-a938-9c22624d662e` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.0, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 2.0 (mean 3.0)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 2.0 (mean 3.2)'}] |

## Census refs without a sculpt script yet

- 03000811  — status unmatched, held: —
- 74001952  — status unmatched, held: —
