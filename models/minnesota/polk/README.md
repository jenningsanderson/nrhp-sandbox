# Polk County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-polk-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 6, "finished": 0, "held": 5, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [82002994](82002994/README.md) | Church of St. Peter--Catholic | Crookston | `bd7cb0f6-f8db-4f6f-92a3-40ec55bf0ed1` | held | HELD | 2.4 |
| [84001646](84001646/README.md) | Crookston Carnegie Public Library | Crookston | `62fbbb7b-13ef-4d87-96b0-ee8077b746f3` | held | HELD | 2.4 |
| [84001648](84001648/README.md) | Davis, E. C., House | Crookston | `cbd5a078-6dd3-436e-9d23-4ad25f9c874f` | held | HELD | 2.4 |
| [84001651](84001651/README.md) | Hamm Brewing Company Beer Depot | East Grand Forks | `7e87092a-203a-48ca-9fc3-ce6d20e61e22` | held | HELD | 1.9 |
| [98001219](98001219/README.md) | Cathedral of the Immaculate Conception | Crookston | `cd4caf44-6002-4354-85ce-61cfb849ded4` | held | HELD | 2.8 |

## Census refs without a sculpt script yet

- 84002709 Crookston Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
