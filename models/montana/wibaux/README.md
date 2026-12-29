# Wibaux County, Montana — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `montana-wibaux-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 2, "finished": 1, "held": 1, "queued": 0, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [90000356](90000356/README.md) | St. Peter's Catholic Church | Wibaux | `431ce6d7-159c-4257-9632-197c50771b6e` | finished | finished | — |

## Census refs without a sculpt script yet

- 71000483  — status held, held: No defensible footprint in latest Overture 2026-12-16.0: nearest e662dbc6 thin 6.5x22m/101m2 vs 25x75ft/174m2 house (likely split/outbuilding), museum polygon 6cb7cb47 is 1837m2 site-scale merged, Pierre Wibaux House place point has no footprint. Held unmatched census entry, no model file.
