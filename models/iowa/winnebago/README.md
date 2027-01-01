# Winnebago County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-winnebago-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 0
- Index counts: `{"entries": 4, "finished": 1, "held": 3, "queued": 0, "unmatched": 0, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [78001271](78001271/README.md) | Thompson, Charles J., House | Forest City | `749b0bda-942a-47a9-b120-42ddfe8b5da5` | finished | PASS | 3.5 |
| [81000275](81000275/README.md) | Winnebago County Courthouse | Forest City | `b4a6e6c7-fccf-45d5-a33a-4b30747bbf79` | held | HELD | 3.2 |
| [84001609](84001609/README.md) | Forest City Public Library | Forest City | `eac0e01c-5129-4cb0-b3ca-5eec98e6ecde` | held | HELD | [{'label': 'Judge table', 'scores': '3.0 / 3.5 / 3.0 / 3.5 / 3.0 / 3.20 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.0 / 3.0 / 3.5 / 3.5 / 2.0 / 3.10 (footprint/massing/roof/facade/identity/mean)'}] |
| [87000507](87000507/README.md) | Round Barn, Norway Township | Scarville | `414c6a94-2828-406b-8241-45aef97f04f5` | held | HELD | [{'label': 'Judge table', 'scores': '3.5 / 3.0 / 3.5 / 3.0 / 1.5 / 2.90 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.5 / 3.0 / 3.5 / 3.0 / 1.5 / 2.90 (footprint/massing/roof/facade/identity/mean)'}] |
