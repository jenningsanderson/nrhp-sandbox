# Klickitat County, Washington — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `washington-klickitat-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 9 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 9, "finished": 6, "held": 0, "queued": 0, "unmatched": 3, "publishableRefs": 6}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [05001063](05001063/README.md) | Trout Lake Tourist Club | Trout Lake | `4816aaa4-3a5a-4a4d-9cf8-98c4ea48b743` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.59 / 3.7 / 4.34 / 3.85 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 3.89 / 3.7 / 4.34 / 3.97 (footprint/massing/roof/facade/identity/mean)'}] |
| [14000613](14000613/README.md) | Klickitat County Courthouse | Goldendale | `b6a9aba8-7759-4375-81fb-cf01ceabdbc8` | finished | PASS | [{'label': 'Judge table', 'scores': '3.45 / 3.15 / 3.11 / 3.2 / 3.78 / 3.34 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.55 / 3.55 / 3.56 / 3.2 / 3.78 / 3.53 (footprint/massing/roof/facade/identity/mean)'}] |
| [74001966](74001966/README.md) | Maryhill | Goldendale | `f88b49c6-6daf-4190-8e49-44cc0c5a15ed` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.72 / 3.7 / 4.3 / 3.86 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 4.02 / 3.7 / 4.3 / 3.98 (footprint/massing/roof/facade/identity/mean)'}] |
| [75001860](75001860/README.md) | Whitcomb Cabin | Glenwood | `dfea5311-116d-4137-8eb8-22e5f9686586` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.59 / 3.7 / 5.0 / 3.98 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 3.89 / 3.7 / 5.0 / 4.1 (footprint/massing/roof/facade/identity/mean)'}] |
| [82004259](82004259/README.md) | Goldendale Free Public Library | Goldendale | `5cea7d8e-7440-4714-8bbd-217c98682f19` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.2 / 3.7 / 3.99 / 3.7 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 3.5 / 3.7 / 3.99 / 3.82 (footprint/massing/roof/facade/identity/mean)'}] |
| [91001439](91001439/README.md) | First Day Advent Christian Church | Maryhill | `ac6e81f1-6b0b-41c9-9b62-b75b8b3d1b41` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.72 / 3.7 / 4.98 / 4.0 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 4.02 / 3.7 / 4.98 / 4.12 (footprint/massing/roof/facade/identity/mean)'}] |

## Census refs without a sculpt script yet

- 100006703  — status unmatched, held: —
- 77001344  — status unmatched, held: —
- 92001294  — status unmatched, held: —
