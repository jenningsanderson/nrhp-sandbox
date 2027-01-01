# Charlton County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-charlton-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 4, "finished": 1, "held": 2, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [80000987](80000987/README.md) | Charlton County Courthouse | Folkston | `393574ff-4291-4248-8c16-eae03f27b953` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3/4 = 3.5'}] |
| [83000186](83000186/README.md) | Hopkins, John M., Cabin | Folkston | `a7e7bded-e931-4db4-90c2-24da597f5050` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3.5/3/2.5 = 3.1'}] |
| [97001089](97001089/README.md) | Mizell, William, Sr., House | Folkston | `d40f0b57-687e-4b22-b9af-fdfee4368e4a` | held | HELD | [{'label': 'Final', 'scores': '3/2.5/3/3/2.5 = 2.8'}] |

## Census refs without a sculpt script yet

- 00000389 Floyds Island Hammock — status unmatched, held: 0 candidates, cabin 201m from point rematch
