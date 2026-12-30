# Pend Oreille County, Washington — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `washington-pend_oreille-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 9 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 9, "finished": 6, "held": 0, "queued": 0, "unmatched": 3, "publishableRefs": 6}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [13000997](13000997/README.md) | Pend Oreille County Courthouse | Newport | `b0ab405b-924c-4fea-b96a-d9506e1bd2af` | finished | PASS | [{'label': 'Judge table', 'scores': '3.45 / 3.15 / 2.85 / 3.2 / 5.0 / 3.53 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.55 / 3.35 / 3.15 / 3.2 / 5.0 / 3.65 (footprint/massing/roof/facade/identity/mean)'}] |
| [79002549](79002549/README.md) | Larson, Lewis P., House | Metaline Falls | `fd0712e0-de55-4080-a2f4-063c74b008c3` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.59 / 3.7 / 4.98 / 3.97 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 3.89 / 3.7 / 4.98 / 4.09 (footprint/massing/roof/facade/identity/mean)'}] |
| [79002550](79002550/README.md) | Washington Hotel | Metaline Falls | `cb81671c-d73e-4b5b-a663-46f0be8f53eb` | finished | PASS | [{'label': 'Judge table', 'scores': '3.7 / 3.6 / 3.72 / 3.7 / 4.99 / 3.94 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.8 / 3.8 / 4.02 / 3.7 / 4.99 / 4.06 (footprint/massing/roof/facade/identity/mean)'}] |
| [88001518](88001518/README.md) | Metaline Falls School | Metaline Falls | `44c8da85-652d-4307-8030-08a8d84c4f41` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.46 / 3.7 / 4.33 / 3.82 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 3.76 / 3.7 / 4.33 / 3.94 (footprint/massing/roof/facade/identity/mean)'}] |
| [96001634](96001634/README.md) | United States Border Station | Metaline Falls | `05068b12-f4c8-47e6-b44d-4bad5296af3d` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.85 / 3.7 / 4.99 / 4.03 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 4.15 / 3.7 / 4.99 / 4.15 (footprint/massing/roof/facade/identity/mean)'}] |
| [97001081](97001081/README.md) | Pend Oreille Mines and Metals Building | Metaline Falls | `fa64fe0f-e0d2-4f65-9430-97d2881e4224` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.46 / 3.7 / 4.62 / 3.88 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 3.76 / 3.7 / 4.62 / 4.0 (footprint/massing/roof/facade/identity/mean)'}] |

## Census refs without a sculpt script yet

- 05001501  — status unmatched, held: —
- 100002394  — status unmatched, held: —
- 82004270  — status unmatched, held: —
