# Granite County, Montana — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `montana-granite-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 7 · packages built: 7 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 8, "finished": 7, "held": 1, "queued": 0, "publishableRefs": 7}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [74001097](74001097/README.md) | Superintendent's House | Philipsburg | `35037030-74ca-4a59-81e2-208dd7d9080b` | finished | finished | — |
| [80002420](80002420/README.md) | Granite County Jail | Philipsburg | `99cd4f11-ad61-42a2-b936-38fc0054de86` | finished | finished | — |
| [82003172](82003172/README.md) | Rock Creek Guard Station (24GN165) | Philipsburg | `5cba2702-7e89-428c-9fae-23d7e7248968` | finished | finished | — |
| [86002787](86002787/README.md) | Ringeling House | Philipsburg | `bf5198c5-d22a-4b76-ad72-fa055368118f` | finished | finished | — |
| [86002788](86002788/README.md) | Doe, M. E., House | Philipsburg | `386bd08d-c8b0-4249-b4f9-3d3d0e56b6b5` | finished | finished | — |
| [86002789](86002789/README.md) | Philipsburg Grade School | Philipsburg | `0ecef72d-9a61-425a-abd4-2dd10ca564ea` | finished | finished | — |
| [86002790](86002790/README.md) | Anderson Lumber Company | Philipsburg | `3c849a20-a849-4127-857e-4952de923809` | finished | finished | — |

## Census refs without a sculpt script yet

- 74001096  — status held, held: No defensible footprint in latest Overture 2026-12-16.0: place point 43m away, nearest building 136m/60m2 vs 98x48ft/437m2 hall ruin. Held unmatched census entry, no model file.
