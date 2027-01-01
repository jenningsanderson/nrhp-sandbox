# Adair County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-adair-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 4 · census refs without sculpt: 2
- Index counts: `{"entries": 6, "finished": 3, "held": 1, "queued": 0, "unmatched": 2, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [15000577](15000577/README.md) | KCS Railway Depot | Stilwell | `9365eae6-8cc7-4a34-8289-4a236cac58fa` | finished | PASS | 3.5 |
| [84002927](84002927/README.md) | Adair County Courthouse | Stilwell | `7a3e4c02-3651-4807-909e-277477cfda87` | held | HELD | 3.2 |
| [84002929](84002929/README.md) | Buffington Hotel | Westville | `440a6eed-79a7-4a5d-942e-0110a1e2dbc9` | finished | PASS | 3.5 |
| [84002934](84002934/README.md) | Opera Block | Westville | `b3148f18-e213-4f60-8937-f6e7c4168ac2` | finished | PASS | 3.5 |

## Census refs without a sculpt script yet

- 04001334 Bushyhead, Rev. Jesse, Grave — status unmatched, held: site: tier S, never forced into a building footprint
- 72001049 Golda's Mill — status unmatched, held: no defensible footprint: nearest candidate 121.4m score 0.0
