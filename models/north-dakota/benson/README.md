# Benson County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-benson-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 6, "finished": 1, "held": 2, "queued": 0, "unmatched": 3, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [78001988](78001988/README.md) | Benson County Courthouse | Minnewaukan | `abfada78-acee-4812-b79d-fbad7ba49330` | held | HELD | 3.2 |
| [85001939](85001939/README.md) | Pierson Farm | York | `742aa54e-876b-4fe5-9630-7c20935d42b6` | held | HELD | 3.4 |
| [94001072](94001072/README.md) | Grace Episcopal Church | Minnewaukan | `516848af-65e8-46b4-97ad-a4b6fd785b89` | finished | PASS | 3.8 |

## Census refs without a sculpt script yet

- 71000629 Fort Totten — status unmatched, held: complex/district-like census only: 17 contributing buildings on 9.81-acre fort square, never forced into one footprint; nearest candidate 150.3m
- 79001768 Viking Lutheran Church — status unmatched, held: no defensible footprint: candidates 138.4/166.9m away (L-shaped 382.6m2, rectangular 91.6m2) do not match cruciform white wood-frame church; extant/active congregation, footprint absent in Overture
- 97000171 West Antelope Bridge — status unmatched, held: structure: tier S, never forced into a building footprint (West Antelope Bridge); no candidates
