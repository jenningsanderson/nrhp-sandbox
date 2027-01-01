# Watonwan County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-watonwan-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 6, "finished": 1, "held": 3, "queued": 0, "unmatched": 2, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [09001152](09001152/README.md) | Grand Opera House | St. James | `0d655ff8-5d47-477c-ada7-b6de451a72f4` | held | HELD | 3.1 |
| [84001714](84001714/README.md) | Flanders' Block | Madelia | `babe2146-b806-4194-8bca-103b7a097775` | finished | PASS | 3.6 |
| [86003591](86003591/README.md) | Watonwan County Courthouse | St. James | `1027da71-bb36-4f5c-a4ea-4abf2fa2403e` | held | HELD | 3.0 |
| [86003599](86003599/README.md) | Nelson and Albin Cooperative Mercantile Association Store | LaSalle | `5df40a0b-088f-4873-8234-d73a62e7c127` | held | HELD | 3.1 |

## Census refs without a sculpt script yet

- 13000883 West Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88002054 Voss, Alfred R., Farmstead — status unmatched, held: unmatched complex: no candidates, 13-building farmstead
