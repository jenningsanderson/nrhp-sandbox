# San Juan County, Washington — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `washington-san_juan-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 21 · sculpt scripts: 9 · packages built: 9 · package failures: 0 · census refs without sculpt: 12
- Index counts: `{"entries": 21, "finished": 7, "held": 2, "queued": 0, "unmatched": 12, "publishableRefs": 7}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01001162](01001162/README.md) | Tacoma Building | Tacoma | `1f2aac91-4d0b-4135-a380-ad629456c744` | held | HELD | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.85 / 3.7 / 2.4 / 3.51 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 4.0 / 4.3 / 3.7 / 2.4 / 3.7 (footprint/massing/roof/facade/identity/mean)'}] |
| [100007711](100007711/README.md) | Center School | Lopez Island | `a492ce8a-3691-410c-bf19-3b14700470d6` | held | HELD | [{'label': 'Judge table', 'scores': '2.9 / 2.7 / 2.5 / 2.7 / 4.45 / 3.05 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.0 / 3.1 / 2.95 / 2.7 / 4.45 / 3.24 (footprint/massing/roof/facade/identity/mean)'}] |
| [78002772](78002772/README.md) | Rosario | Orcas Island | `23ff7716-68be-461e-b9d2-858f18dbd96c` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.72 / 3.7 / 4.98 / 4.0 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 4.02 / 3.7 / 4.98 / 4.12 (footprint/massing/roof/facade/identity/mean)'}] |
| [82004284](82004284/README.md) | Orcas Hotel | Orcas | `aaaa3010-1f09-40b1-a56d-b61f54697640` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.59 / 3.7 / 3.82 / 3.74 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 3.89 / 3.7 / 3.82 / 3.86 (footprint/massing/roof/facade/identity/mean)'}] |
| [84003603](84003603/README.md) | San Juan County Courthouse | Friday Harbor | `7f6112e1-f250-4eed-981e-c86124a2138b` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.33 / 3.7 / 3.28 / 3.58 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 3.63 / 3.7 / 3.28 / 3.7 (footprint/massing/roof/facade/identity/mean)'}] |
| [86001017](86001017/README.md) | Doe Bay General Store and Post Office | Doe Bay, Orcas Island | `736182cc-308c-48fd-ae58-53ef73e616c3` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.72 / 3.7 / 4.62 / 3.93 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 4.02 / 3.7 / 4.62 / 4.05 (footprint/massing/roof/facade/identity/mean)'}] |
| [87001457](87001457/README.md) | Crow Valley School | Eastsound | `95cf65fd-e38a-402f-99b7-9aa8cfbe1fd0` | finished | PASS | [{'label': 'Judge table', 'scores': '3.7 / 3.6 / 3.46 / 3.7 / 4.94 / 3.88 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.8 / 3.8 / 3.76 / 3.7 / 4.94 / 4.0 (footprint/massing/roof/facade/identity/mean)'}] |
| [94001431](94001431/README.md) | Emmanuel Episcopal Church | Eastsound | `ed93017d-f6b2-443c-8838-86b0fe24fee3` | finished | PASS | [{'label': 'Judge table', 'scores': '3.7 / 3.6 / 3.59 / 3.7 / 3.44 / 3.61 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.8 / 3.8 / 3.89 / 3.7 / 3.44 / 3.73 (footprint/massing/roof/facade/identity/mean)'}] |
| [94001437](94001437/README.md) | Port Stanley School | Lopez Island | `41fbf313-96f6-4c23-a203-507390fed2e2` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.46 / 3.7 / 5.0 / 3.95 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 3.76 / 3.7 / 5.0 / 4.07 (footprint/massing/roof/facade/identity/mean)'}] |

## Census refs without a sculpt script yet

- 01001473  — status unmatched, held: —
- 07000136  — status unmatched, held: —
- 09000465  — status unmatched, held: —
- 12001140  — status unmatched, held: —
- 12001161  — status unmatched, held: —
- 66000369  — status unmatched, held: —
- 73001886  — status unmatched, held: —
- 77001355  — status unmatched, held: —
- 77001356  — status unmatched, held: —
- 78002771  — status unmatched, held: —
- 85002919  — status unmatched, held: —
- 93000367  — status unmatched, held: —
