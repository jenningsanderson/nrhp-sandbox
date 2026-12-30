# Okanogan County, Washington — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `washington-okanogan-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 15 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 9
- Index counts: `{"entries": 15, "finished": 5, "held": 1, "queued": 0, "unmatched": 9, "publishableRefs": 5}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100002814](100002814/README.md) | Fort Okanogan Interpretive Center | Brewster | `e7f3df47-ae75-46d6-bc13-c4ef76c1379f` | held | HELD | [{'label': 'Judge table', 'scores': '3.45 / 3.15 / 2.98 / 3.2 / 2.96 / 3.15 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.55 / 3.55 / 3.43 / 3.2 / 2.96 / 3.34 (footprint/massing/roof/facade/identity/mean)'}] |
| [81000588](81000588/README.md) | Bonaparte Mountain Cabin | Tonasket | `f521a665-4423-4898-aa5f-dce6326d7355` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.2 / 3.7 / 4.99 / 3.9 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 3.5 / 3.7 / 4.99 / 4.02 (footprint/massing/roof/facade/identity/mean)'}] |
| [82004268](82004268/README.md) | Waring, Guy, Cabin | Winthrop | `a095efd5-d6eb-43c3-9243-251fd9d763ba` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.46 / 3.7 / 4.76 / 3.9 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 3.76 / 3.7 / 4.76 / 4.02 (footprint/massing/roof/facade/identity/mean)'}] |
| [91000650](91000650/README.md) | US Post Office--Okanogan Main | Okanogan | `7c99d149-975a-4da0-ae14-9c8593fcbef2` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.72 / 3.7 / 4.16 / 3.84 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 4.02 / 3.7 / 4.16 / 3.96 (footprint/massing/roof/facade/identity/mean)'}] |
| [91000651](91000651/README.md) | US Post Office--Omak Main | Omak | `ecff2c33-f6bd-42eb-a969-060cfa9a6b51` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.59 / 3.7 / 4.02 / 3.78 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 3.89 / 3.7 / 4.02 / 3.9 (footprint/massing/roof/facade/identity/mean)'}] |
| [95000805](95000805/README.md) | Okanogan County Courthouse | Okanogan | `b7733130-0e94-4b15-bb1a-bdadfab5f3d1` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.72 / 3.7 / 4.13 / 3.83 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 4.02 / 3.7 / 4.13 / 3.95 (footprint/massing/roof/facade/identity/mean)'}] |

## Census refs without a sculpt script yet

- 72001279  — status unmatched, held: —
- 73001883  — status unmatched, held: —
- 74001969  — status unmatched, held: —
- 74001970  — status unmatched, held: —
- 75001863  — status unmatched, held: —
- 78002764  — status unmatched, held: —
- 82004267  — status unmatched, held: —
- 86000814  — status unmatched, held: —
- 86000841  — status unmatched, held: —
