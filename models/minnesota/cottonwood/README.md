# Cottonwood County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-cottonwood-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 4, "finished": 0, "held": 3, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [77000728](77000728/README.md) | Cottonwood County Courthouse | Windom | `53a6892b-356e-4344-8521-aade1c6e68cc` | held | HELD | 3.1 |
| [86001285](86001285/README.md) | Bargen, Isaac, House | Mountain Lake | `24d21fb5-8b55-4e57-9619-f0118593682a` | held | HELD | 2.3 |
| [86001286](86001286/README.md) | Chicago, St. Paul, Minneapolis, and Omaha Depot | Westbrook | `97ff5fbc-4360-40ae-bc73-24b8f352dd0a` | held | HELD | 2.7 |

## Census refs without a sculpt script yet

- 70000291 Jeffers Petroglyphs Site — status unmatched, held: site: tier S, never forced into a building footprint
