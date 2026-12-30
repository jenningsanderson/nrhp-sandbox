# Pacific County, Washington — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `washington-pacific-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 20 · sculpt scripts: 8 · packages built: 8 · package failures: 0 · census refs without sculpt: 12
- Index counts: `{"entries": 20, "finished": 8, "held": 0, "queued": 0, "unmatched": 12, "publishableRefs": 8}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100002409](100002409/README.md) | Shogren Cottage | Ocean Park | `f54a417a-3a93-4270-bfc2-e297bf414660` | finished | PASS | [{'label': 'Judge table', 'scores': '3.45 / 3.15 / 3.11 / 3.2 / 4.3 / 3.44 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.55 / 3.35 / 3.41 / 3.2 / 4.3 / 3.56 (footprint/massing/roof/facade/identity/mean)'}] |
| [77001348](77001348/README.md) | Pacific County Courthouse | South Bend | `5b6a6405-f0d3-41ee-bec6-9e261d83c5bf` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.72 / 3.7 / 4.99 / 4.0 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 4.02 / 3.7 / 4.99 / 4.12 (footprint/massing/roof/facade/identity/mean)'}] |
| [78002765](78002765/README.md) | Shelburne Hotel | Seaview | `93c50cd9-91a1-446b-b893-81b05fa6f609` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.72 / 3.7 / 4.12 / 3.83 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 4.02 / 3.7 / 4.12 / 3.95 (footprint/massing/roof/facade/identity/mean)'}] |
| [78002766](78002766/README.md) | Tokeland Hotel | Tokeland | `f075efa0-ef76-42d1-adfd-1092cbe2912e` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.33 / 3.7 / 4.69 / 3.86 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 3.63 / 3.7 / 4.69 / 3.98 (footprint/massing/roof/facade/identity/mean)'}] |
| [79002546](79002546/README.md) | Klipsan Beach Life Saving Station | Klipsan Beach | `2465d816-6662-4a25-b2e7-faedf6355168` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.98 / 3.7 / 4.87 / 4.03 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 4.28 / 3.7 / 4.87 / 4.15 (footprint/massing/roof/facade/identity/mean)'}] |
| [80004007](80004007/README.md) | Columbia River Quarantine Station | Knappton | `82fe98bf-6137-4774-adcd-7018aa8c6aaf` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.2 / 3.7 / 5.0 / 3.9 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 3.5 / 3.7 / 5.0 / 4.02 (footprint/massing/roof/facade/identity/mean)'}] |
| [82004269](82004269/README.md) | South Bend Carnegie Public Library | South Bend | `d94a738d-457d-40ad-966b-6195beef3d9f` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.33 / 3.7 / 4.98 / 3.92 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 3.63 / 3.7 / 4.98 / 4.04 (footprint/massing/roof/facade/identity/mean)'}] |
| [91000654](91000654/README.md) | US Post Office--Raymond Main | Raymond | `769599f0-cb9f-4e4a-b21d-bede95514250` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.72 / 3.7 / 4.42 / 3.89 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 4.02 / 3.7 / 4.42 / 4.01 (footprint/massing/roof/facade/identity/mean)'}] |

## Census refs without a sculpt script yet

- 100011981  — status unmatched, held: —
- 66000747  — status unmatched, held: —
- 75001864  — status unmatched, held: —
- 76001898  — status unmatched, held: —
- 77001347  — status unmatched, held: —
- 77001349  — status unmatched, held: —
- 79002547  — status unmatched, held: —
- 79002548  — status unmatched, held: —
- 86000358  — status unmatched, held: —
- 88000597  — status unmatched, held: —
- 88000604  — status unmatched, held: —
- 91000540  — status unmatched, held: —
