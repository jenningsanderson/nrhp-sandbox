# Moffat County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-moffat-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 13 · sculpt scripts: 5 · census refs without sculpt: 8
- Index counts: `{"entries": 13, "finished": 1, "held": 4, "queued": 1, "unmatched": 7, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [13000080](13000080/README.md) | Lay School | Lay | `19e26176-e61e-49b8-959d-a0dfef80ce55` | held | HELD | 3.2 |
| [75000525](75000525/README.md) | Old Ladore School | Brown's Park | `f5a4eae2-b42a-4773-9f40-7c0fed18f3ce` | finished | PASS | 3.6 |
| [92000810](92000810/README.md) | State Armory | Craig | `7a748469-76d5-43d8-8c84-9c8e70440617` | held | HELD | 3.1 |
| [95001511](95001511/README.md) | Vanatta Apartments | Craig | `b1c31f31-7bca-467a-879f-73b072f2d71a` | held | HELD | 3.4 |
| [97000793](97000793/README.md) | First National Bank Building | Craig | `e7fcc716-b371-446b-b525-ae25a712a20e` | held | HELD | 2.9 |

## Census refs without a sculpt script yet

- 00000740 Bromide Charcoal Kilns — status unmatched, held: structure: tier S, never forced into a building footprint
- 100008788 Craig School #2 — status queued, held: matched strong candidate, sculpt queued (wave continues); identity/evidence check at sculpt time
- 75000526 Marcia (pullman car) — status unmatched, held: structure: tier S, never forced into a building footprint
- 78000873 Two-Bar Ranch — status unmatched, held: site: tier S, never forced into a building footprint
- 86003392 Chew, Rial, Ranch Complex — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86003395 Julien, Denis, Inscription — status unmatched, held: site: tier S, never forced into a building footprint
- 86003399 Upper Wade and Curtis Cabin — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94000394 Mantle's Cave — status unmatched, held: site: tier S, never forced into a building footprint
