# Stevens County, Washington — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `washington-stevens-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 18 · sculpt scripts: 8 · packages built: 8 · package failures: 0 · census refs without sculpt: 10
- Index counts: `{"entries": 18, "finished": 8, "held": 0, "queued": 0, "unmatched": 10, "publishableRefs": 8}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [79002559](79002559/README.md) | Keller House | Colville | `669fed1d-e975-40ac-810e-80bca9f6f09e` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.85 / 3.7 / 3.02 / 3.63 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 4.15 / 3.7 / 3.02 / 3.75 (footprint/massing/roof/facade/identity/mean)'}] |
| [79002560](79002560/README.md) | McCauley, H. M., House | Colville | `0b3a5ec6-f5e8-4247-aa0d-32b1f1658f8a` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.85 / 3.7 / 5.0 / 4.03 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 4.15 / 3.7 / 5.0 / 4.15 (footprint/massing/roof/facade/identity/mean)'}] |
| [90000670](90000670/README.md) | Winslow, Colburn T., House | Colville | `30f98025-2d0b-4272-b2d7-4c2ad0d0d439` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.85 / 3.7 / 4.5 / 3.93 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 4.15 / 3.7 / 4.5 / 4.05 (footprint/massing/roof/facade/identity/mean)'}] |
| [91000644](91000644/README.md) | US Post Office--Colville Main | Colville | `e6ff8e9d-5a77-4cb0-b480-7dd18d193c1a` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.85 / 3.7 / 4.14 / 3.86 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 4.15 / 3.7 / 4.14 / 3.98 (footprint/massing/roof/facade/identity/mean)'}] |
| [92001592](92001592/README.md) | Loon Lake School | Loon Lake | `bad6598c-39b9-4c67-8431-920a7f31bc43` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.72 / 3.7 / 3.61 / 3.73 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 4.02 / 3.7 / 3.61 / 3.85 (footprint/massing/roof/facade/identity/mean)'}] |
| [95000807](95000807/README.md) | Rickey Block | Colville | `50c76810-147a-4680-83e8-d907be3b67b1` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.46 / 3.7 / 4.94 / 3.94 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 3.76 / 3.7 / 4.94 / 4.06 (footprint/massing/roof/facade/identity/mean)'}] |
| [95000809](95000809/README.md) | Colville Flour Mill | Colville | `2355946b-8a21-4163-93b1-ea665b64c15a` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.2 / 3.7 / 4.39 / 3.78 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 3.5 / 3.7 / 4.39 / 3.9 (footprint/massing/roof/facade/identity/mean)'}] |
| [97000319](97000319/README.md) | Opera House and I. O. O. F. Lodge | Colville | `11466201-846a-4538-9722-7e1a37abbf93` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.33 / 3.7 / 4.96 / 3.92 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 3.63 / 3.7 / 4.96 / 4.04 (footprint/massing/roof/facade/identity/mean)'}] |

## Census refs without a sculpt script yet

- 03000862  — status unmatched, held: —
- 74001981  — status unmatched, held: —
- 79002561  — status unmatched, held: —
- 82004296  — status unmatched, held: —
- 82004297  — status unmatched, held: —
- 88002737  — status unmatched, held: —
- 88002738  — status unmatched, held: —
- 95000624  — status unmatched, held: —
- 95000808  — status unmatched, held: —
- 98001418  — status unmatched, held: —
