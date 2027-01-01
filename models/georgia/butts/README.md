# Butts County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-butts-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 4, "finished": 0, "held": 2, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [77000411](77000411/README.md) | J. R. Carmichael House | Jackson | `71d37d5d-5119-46ba-90e1-51542663e17d` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.0'}] |
| [80000982](80000982/README.md) | Butts County Courthouse | Jackson | `50534706-2ade-4125-b31e-cc1d1049acf0` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.0'}] |

## Census refs without a sculpt script yet

- 73000612 Indian Springs Hotel — status unmatched, held: nearest score 5.4 dist 34.6m, identity not defensible
- 99000293 Idlewilde — status unmatched, held: nearest score 1.9 dist 38.1m possibly merged
