# Skamania County, Washington — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `washington-skamania-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 4, "finished": 2, "held": 0, "queued": 0, "unmatched": 2, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [07000895](07000895/README.md) | Region Six Personnel Training Station | Gifford Pinchot National Forest | `83ac3864-06c6-4743-b739-d6106cf29198` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 2.5 (mean 3.3)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 2.5 (mean 3.3)'}] |
| [07001387](07001387/README.md) | Underwood, Edward and Isabelle, Farm--Five Oaks Farm | Underwood | `b203f667-2b6d-47e8-8124-480f35bcd3ee` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 1.5 (mean 2.9)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 1.5 (mean 2.9)'}] |

## Census refs without a sculpt script yet

- 100001939  — status unmatched, held: —
- 13000748  — status unmatched, held: —
