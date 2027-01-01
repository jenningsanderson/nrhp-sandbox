# Adams County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-adams-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 5, "finished": 0, "held": 2, "queued": 0, "unmatched": 3, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [91000119](91000119/README.md) | Adams County Jail | Corning | `170193bd-7dcf-4afa-ab96-13c4ccf705b0` | held | HELD | 3.1 |
| [93000954](93000954/README.md) | Corning Opera House | Corning | `c5db4551-9e04-4035-b691-685298c0890d` | held | HELD | 2.9 |

## Census refs without a sculpt script yet

- 00000917 Odell, Noah, House — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 12000318 Corning Commercial Historic District — status unmatched, held: district: census only, contributing buildings not individually matched this run
- 98000774 Snider Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
