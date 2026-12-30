# Island County, Washington — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `washington-island-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 15 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 9
- Index counts: `{"entries": 15, "finished": 6, "held": 0, "queued": 0, "unmatched": 9, "publishableRefs": 6}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100004771](100004771/README.md) | Deception Pass State Park-Cornet Bay Incinerator | Oak Harbor | `692161fd-3c10-46a5-b5d4-bf59b69b99dc` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.0, openings/bays 2.5, features 3.0, materials/color 3.5, footprint fit 2.0 (mean 2.8)'}, {'label': 'Final', 'scores': 'massing/roof 3.0, openings/bays 2.5, features 3.0, materials/color 3.5, footprint fit 2.0 (mean 2.8)'}] |
| [100008426](100008426/README.md) | Haller, Colonel Granville & Henrietta, House | Coupeville | `96f258d9-feb5-4f2b-b493-a9bf66324605` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 2.5, openings/bays 2.5, features 2.5, materials/color 2.5, footprint fit 3.5 (mean 2.7)'}, {'label': 'Final', 'scores': 'massing/roof 2.5, openings/bays 2.5, features 2.5, materials/color 2.5, footprint fit 3.5 (mean 2.7)'}] |
| [100012445](100012445/README.md) | Schooner SUVA | Coupeville | `b2789882-e069-4ed5-a8d0-7c6d83a7b379` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 2.5, openings/bays 2.0, features 3.0, materials/color 2.5, footprint fit 2.5 (mean 2.5)'}, {'label': 'Final', 'scores': 'massing/roof 2.5, openings/bays 2.0, features 3.0, materials/color 2.5, footprint fit 2.5 (mean 2.5)'}] |
| [11000986](11000986/README.md) | Kristoferson Dairy | Stanwood | `d51cce97-cad6-477a-b128-4f74e9f77bf7` | finished | PASS | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.5, materials/color 3.5, footprint fit 4.5 (mean 3.6)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.0, features 3.5, materials/color 3.5, footprint fit 4.5 (mean 3.6)'}] |
| [91000630](91000630/README.md) | Olympic Club | Langley | `0b70b586-c397-430c-b119-9509899abab9` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.0, footprint fit 3.5 (mean 3.4)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.0, footprint fit 3.5 (mean 3.4)'}] |
| [98001186](98001186/README.md) | Utsalady Ladies Aid Building | Camano Island | `7e345305-bbb9-4f47-b625-81c95a2ed3dd` | finished | HELD | [{'label': 'Initial', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 2.5 (mean 3.3)'}, {'label': 'Final', 'scores': 'massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 2.5 (mean 3.3)'}] |

## Census refs without a sculpt script yet

- 01000505  — status unmatched, held: —
- 100004645  — status unmatched, held: —
- 100004647  — status unmatched, held: —
- 100004769  — status unmatched, held: —
- 100004770  — status unmatched, held: —
- 100004772  — status unmatched, held: —
- 73001869  — status unmatched, held: —
- 77001334  — status unmatched, held: —
- 78002746  — status unmatched, held: —
