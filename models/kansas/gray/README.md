# Gray County, Kansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `kansas-gray-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 6, "finished": 2, "held": 1, "queued": 0, "unmatched": 3, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [09000873](09000873/README.md) | Gray County Courthouse (Old) | Cimarron | `f0c22136-e999-4f22-ae48-39f7e84e3786` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/3/3 = 3.60'}] |
| [09001204](09001204/README.md) | Barton, Welborn 'Doc', House | Ingalls | `82570984-0751-47b7-8830-1b6273bf49a9` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}] |
| [83000428](83000428/README.md) | Cimarron Hotel | Cimarron | `a236c8c0-a501-4c7e-9536-2d5e60749f6a` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/4 = 3.80'}] |

## Census refs without a sculpt script yet

- 100004201 Cimarron City Jail — status unmatched, held: jail footprint absent too small
- 14000857 Soule Canal-Gray County Segment 1 — status unmatched, held: structure: tier S, never forced into a building footprint
- 14000858 Soule Canal-Gray County Segment 2 — status unmatched, held: structure: tier S, never forced into a building footprint
