# Franklin County, Washington — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `washington-franklin-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 7, "finished": 3, "held": 0, "queued": 0, "unmatched": 4, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100008226](100008226/README.md) | Morningstar Baptist Church | Pasco | `29d4d7b2-1328-4e42-bdab-b23df53a2846` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 2.5, openings/bays 2.5, features 2.5, materials/color 2.5, footprint fit 3.5 (mean 2.7)'}, {'label': 'Final', 'scores': 'massing/roof 2.5, openings/bays 2.5, features 2.5, materials/color 2.5, footprint fit 3.5 (mean 2.7)'}] |
| [78002740](78002740/README.md) | Franklin County Courthouse | Pasco | `29781709-49be-4d82-a7ff-5022bcdf9c9f` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.0, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 2.0 (mean 3.0)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 2.0 (mean 3.2)'}] |
| [82004212](82004212/README.md) | Pasco Carnegie Library | Pasco | `efffaea0-eca7-4b38-b26e-e516328dba90` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.0 (mean 3.4)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.0 (mean 3.4)'}] |

## Census refs without a sculpt script yet

- 07000364  — status unmatched, held: —
- 100003280  — status unmatched, held: —
- 100008491  — status unmatched, held: —
- 79002532  — status unmatched, held: —
