# Billings County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-billings-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 8, "finished": 4, "held": 1, "queued": 0, "unmatched": 3, "publishableRefs": 4}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [75001299](75001299/README.md) | Chateau de Mores | Medora | `f700b4c9-f891-4da0-ab25-f98b97eea558` | held | HELD | 3.3 |
| [77001016](77001016/README.md) | Billings County Courthouse | Medora | `02b2bbe1-69f7-4e61-9e9a-90d8a91358b3` | finished | PASS | 3.5 |
| [77001017](77001017/README.md) | St. Mary's Catholic Church | Medora | `50382ff0-c74b-4377-b684-70c753bb7c85` | finished | PASS | 3.9 |
| [77001018](77001018/README.md) | Von Hoffman House | Medora | `58810346-bc6b-4c96-9fa2-18e53e7ce01b` | finished | PASS | 3.6 |
| [94000731](94000731/README.md) | Peaceful Valley Ranch | Medora | `e52fd38a-ecea-4303-a17d-40b22856df66` | finished | PASS | 3.5 |

## Census refs without a sculpt script yet

- 100003204 De Mores Memorial Park — status unmatched, held: site: tier S/district, census only (De Mores Memorial Park)
- 75001300 De Mores Packing Plant Ruins — status unmatched, held: site: tier S, ruins, census only (De Mores Packing Plant Ruins)
- 76002271 Initial Rock — status unmatched, held: site: tier S, census only (Initial Rock)
