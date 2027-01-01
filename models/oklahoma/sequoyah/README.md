# Sequoyah County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-sequoyah-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 7, "finished": 1, "held": 2, "queued": 0, "unmatched": 4, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03000096](03000096/README.md) | First Presbyterian Church | Sallisaw | `c72b263e-9571-4f0f-aa4b-69f39b3ba7d3` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/3 = 3.20'}] |
| [66000634](66000634/README.md) | Sequoyah's Cabin | Akins | `80f1f9af-0861-4290-98a8-88b571d718b8` | finished | PASS | 3.8 |
| [80003300](80003300/README.md) | Citizen's State Bank | Marble City | `92194aa1-414f-48dc-8008-3408c1300a56` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |

## Census refs without a sculpt script yet

- 73001570 Dwight Mission — status unmatched, held: no candidate footprint within 300m of NRHP point
- 80003301 Faulkner, Judge Franklin, House — status unmatched, held: no defensible footprint: nearest candidate 11.8m score 28.2
- 84003432 Hines Round Barn — status unmatched, held: no defensible footprint: nearest candidate 0.0m score 90.0
- 97000614 Sallisaw High School — status unmatched, held: no defensible footprint: nearest candidate 18.4m score 21.6
