# Clarke County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-clarke-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 8, "finished": 4, "held": 1, "queued": 0, "unmatched": 3, "publishableRefs": 4}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [06001161](06001161/README.md) | Cowles House | Osceola | `ebc65fff-130b-4f44-a96f-97c63ccd63cc` | finished | PASS | 3.5 |
| [08001283](08001283/README.md) | Chicago, Burlington and Quincy Depot | Osceola | `639cd0fe-ba30-4325-ba5f-7ad881892342` | finished | PASS | 3.7 |
| [10000421](10000421/README.md) | Osceola Masonic Block | Osceola | `e203f85a-e348-449a-a519-22dd01b21d8b` | held | HELD | 3.4 |
| [77000501](77000501/README.md) | Dickinson Webster House | Osceola | `16aeb303-7ff2-43c0-b312-e531c5c548f2` | finished | PASS | 3.5 |
| [96000361](96000361/README.md) | Temple, Marcellus Luther and Julia Protzman, House | Osceola | `22fd558d-23b3-4a54-9523-4ba251c95005` | finished | PASS | 3.5 |

## Census refs without a sculpt script yet

- 00001074 Kyte, John and Mary Jane, Farmstead District — status unmatched, held: district: census only, contributing buildings not individually matched this run
- 100001971 Osceola Commercial Historic District — status unmatched, held: district: census only, contributing buildings not individually matched this run
- 83000348 Banta, J. V., House — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
