# De Baca County, New-Mexico — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-mexico-de_baca-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 4, "finished": 1, "held": 1, "queued": 0, "unmatched": 2, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03000798](03000798/README.md) | Fort Sumner Community House | Fort Sumner | `b1a0cc5e-ddd5-4184-90a7-5878ffa74fac` | held | HELD | [{'label': 'Final', 'scores': '3.0/2.5/2.0/3.5/3.0 = 2.8'}, {'label': 'Re-Judge', 'scores': '3.0/3.0/3.0/3.5/3.0 = 3.1'}, {'label': 'Re-Judge', 'scores': '3/3/3.5/3.5/3 = 3.2'}] |
| [87000896](87000896/README.md) | De Baca County Courthouse | Fort Sumner | `fb2fa8bc-81f9-4fe5-8116-e6c20fbe85e2` | finished | PASS | [{'label': 'Final', 'scores': '4.0/3.0/2.5/3.5/4.5 = 3.5'}, {'label': 'Re-Judge', 'scores': '4.0/3.5/3.5/3.5/4.5 = 3.8'}] |

## Census refs without a sculpt script yet

- 08000575 Fort Sumner Cemetery Wall and Entry — status unmatched, held: structure: tier S, never forced into a building footprint
- 79001539 Fort Sumner Railroad Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
