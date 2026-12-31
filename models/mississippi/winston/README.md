# Winston County, Mississippi — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `mississippi-winston-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 4 · census refs without sculpt: 3
- Index counts: `{"entries": 7, "finished": 3, "held": 1, "queued": 0, "unmatched": 3, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000332](00000332/README.md) | Foster--Fair House | Louisville | `d25f2df7-b406-4649-ac65-2cda5b4f3451` | held | HELD | 3.4 |
| [11000110](11000110/README.md) | Baptist Church of Christ at Sardis | Louisville | `881ae9a4-3f05-47d9-bfc4-1e260f87af09` | finished | PASS | 3.6 |
| [94000064](94000064/README.md) | Smyth, Benjamin Franklin, House | Louisville | `b84aaf90-c1ac-4d8a-beeb-fac4e110a884` | finished | PASS | 3.5 |
| [94000065](94000065/README.md) | Masonic Hall, Old | Louisville | `675ab77e-3019-42cc-94fd-15d5393677e3` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 11000473 Downtown Louisville Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 75001061 Old Robinson Road — status unmatched, held: structure: tier S, never forced into a building footprint
- 98001333 Legion State Park — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
