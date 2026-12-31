# Bethel County, Alaska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `alaska-bethel-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 6, "finished": 0, "held": 2, "queued": 0, "unmatched": 4, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [80004585](80004585/README.md) | St. Sergius Chapel | Chuathbaluk | `cd22b7d4-053a-49a6-92b3-1d089c4a621b` | held | HELD | 3.1 |
| [91000385](91000385/README.md) | St. Nicholas Russian Orthodox Church | Kwethluk | `b091dea0-b5d8-4cb9-b882-1e08913730fb` | held | HELD | 2.9 |

## Census refs without a sculpt script yet

- 80000748 St. Jacob's Church — status unmatched, held: point-in-footprint candidate is 'St. James Orthodox Church' 26.3x13.4 m / 355 m2, far larger than nomination St. Jacob's 62x23 ft (18.9x7.0 m): replacement church, wrong building; historic church has no defensible footprint in Overture near NRHP point
- 80004583 Sts. Constantine and Helen Chapel — status unmatched, held: no defensible footprint: only candidate 183 m from NRHP point, unnamed
- 80004586 St. Seraphim Chapel — status unmatched, held: nearest candidate 31.5 m is a near-square 9.0x7.6 m building by the school; nomination old church is a 45 ft tri-part log church and a new church was built 1975, so candidate is likely the replacement; identity not defensible
- 90001551 First Mission House — status unmatched, held: nearest footprint 10 m is a 24.8x24.6 m / 615 m2 square (museum-scale complex building), explicitly rejected as wrong building for the 38'6 x 16'8 ft mission house; next candidates 12.1x11.3 m and 11.0x8.9 m also do not fit nomination dims; no defensible footprint
