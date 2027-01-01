# Kossuth County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-kossuth-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 6, "finished": 3, "held": 2, "queued": 0, "unmatched": 1, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [13001077](13001077/README.md) | G.A.R. Memorial Hall | Algona | `8472d96a-fb13-4430-9d86-2a93adfa07b9` | finished | HELD | [{'label': 'Judge table', 'scores': '4.0 / 3.0 / 3.5 / 3.5 / 3.0 / 3.40 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.0 / 3.5 / 3.5 / 3.5 / 3.0 / 3.50 (footprint/massing/roof/facade/identity/mean)'}] |
| [14001006](14001006/README.md) | Algona Junior and Senior High School Building and High School Building Annex | Algona | `ccb32636-80c0-41df-861c-6b6df9841966` | held | HELD | [{'label': 'Judge table', 'scores': '2.5 / 2.5 / 3.0 / 3.5 / 1.5 / 2.60 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '2.5 / 3.0 / 3.0 / 3.5 / 1.5 / 2.70 (footprint/massing/roof/facade/identity/mean)'}] |
| [92001662](92001662/README.md) | Lu Verne City Jail | Lu Verne | `021d8222-d719-432f-8288-b5d83fdd6448` | finished | PASS | [{'label': 'Judge table', 'scores': '3.5 / 3.5 / 3.0 / 3.5 / 3.5 / 3.40 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.0 / 3.5 / 3.5 / 3.5 / 3.5 / 3.60 (footprint/massing/roof/facade/identity/mean)'}] |
| [93000654](93000654/README.md) | Dau, William C. and Hertha, House | Algona | `45adab23-aff2-468f-b54d-6ed92cdd5b05` | held | HELD | [{'label': 'Judge table', 'scores': '2.5 / 2.5 / 2.5 / 3.0 / 3.0 / 2.70 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.5 / 3.0 / 3.0 / 3.5 / 3.5 / 3.30 (footprint/massing/roof/facade/identity/mean)'}] |
| [98000250](98000250/README.md) | Land and Loan Office Building | Algona | `d6ce60a0-6a07-44cc-b9e8-419fbfbb2a84` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.5 / 4.0 / 3.5 / 4.0 / 3.80 (footprint/massing/roof/facade/identity/mean)'}] |

## Census refs without a sculpt script yet

- 98000535 Des Moines River Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
