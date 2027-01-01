# Hamilton County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-hamilton-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 8, "finished": 0, "held": 4, "queued": 0, "unmatched": 4, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [82002619](82002619/README.md) | Webster City Post Office | Webster City | `19604a2b-32c2-421c-b4b0-338186578151` | held | HELD | 2.9 |
| [83000362](83000362/README.md) | State Bank of Stratford | Stratford | `1dc07e00-6ff2-4653-b527-6597fe26f500` | held | HELD | 3.1 |
| [96000057](96000057/README.md) | Zitterell, William J. and Hattie J., House | Webster City | `9105948a-9737-4f69-bb42-d7768274b576` | held | HELD | 3.0 |
| [96000518](96000518/README.md) | Schultz Brothers Drug Store | Williams | `baadd165-9e8b-41ed-bb29-7aa74eff2456` | held | HELD | 3.1 |

## Census refs without a sculpt script yet

- 83000361 Kendall Young Public Library — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 86001434 Oakland, William, Round Barn — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 98000519 Tremaine Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 98000776 Albright Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
