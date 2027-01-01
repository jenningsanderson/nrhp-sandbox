# Jackson County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-jackson-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 1 · census refs without sculpt: 2
- Index counts: `{"entries": 3, "finished": 1, "held": 0, "queued": 0, "unmatched": 2, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03000960](03000960/README.md) | Hog Park Guard Station | Cowdry | `31b0cb1f-816d-4ae9-bc9d-2c620223f79e` | finished | PASS | 3.5 |

## Census refs without a sculpt script yet

- 07000998 Lake Agnes Cabin — status unmatched, held: no defensible footprint: nearest candidate 37.3m score 2.7
- 100000474 Colorado State Forest Building Complex — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
