# Ramsey County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-ramsey-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 15 · sculpt scripts: 13 · packages built: 13 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 15, "finished": 2, "held": 11, "queued": 0, "unmatched": 2, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000923](01000923/README.md) | Devils Lake Masonic Temple | Devils Lake | `4ee06a0d-8bae-4d8b-8612-2768045ff461` | held | HELD | 3.2 |
| [02000132](02000132/README.md) | Devils Lake Carnegie Library | Devils Lake | `962763e0-0d4f-466e-8eb0-9beed604e30e` | held | HELD | 3.1 |
| [02000669](02000669/README.md) | Episcopal Church of the Advent--Guild Hall | Devil's Lake | `f6c4e5f9-e20c-40b3-b367-0c4796da730c` | held | HELD | 3.0 |
| [03000871](03000871/README.md) | Central High School | Devils Lake | `f45865e4-89d4-4fff-baac-d2b9ea55518a` | held | HELD | 2.8 |
| [08000679](08000679/README.md) | Westminster Presbyterian Church | Devils Lake | `c94e1ae9-51af-4d65-93ba-2ed616f267b8` | held | HELD | 3.3 |
| [08000680](08000680/README.md) | Methodist Episcopal Church | Devils Lake | `24516ce5-d853-49e2-a831-ceaf6e991467` | held | HELD | 3.1 |
| [15000106](15000106/README.md) | St. Olaf Lutheran Church | Devils Lake | `e1e7b844-401b-43d1-8009-f8df7c00fb3d` | held | HELD | 3.0 |
| [78001993](78001993/README.md) | US Post Office and Courthouse | Devils Lake | `14db5235-4972-422c-ae37-95926835b414` | finished | PASS | 3.5 |
| [78003452](78003452/README.md) | Ramsey County Sheriff's House | Devils Lake | `525c2bfe-5e77-457b-a57b-686831c11ea3` | held | HELD | 3.3 |
| [83001939](83001939/README.md) | St. Mary's Academy | Devils Lake | `c73adde1-571a-4fb3-b7c4-24f6ea0b2efb` | held | HELD | 3.3 |
| [85002797](85002797/README.md) | Bangs--Wineman Block | Devils Lake | `1ca4fd16-9b54-4a27-a474-9f3b8010992d` | held | HELD | 3.2 |
| [86001915](86001915/README.md) | Locke Block | Devils Lake | `3c5391e7-2bce-4466-9c69-178c1152b645` | finished | PASS | 3.6 |
| [88000985](88000985/README.md) | Newport Apartments | Devils Lake | `d53625ac-77bc-4748-839d-8b3e6d94e79d` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

- 100001035 Sons of Jacob Cemetery — status unmatched, held: site: Sons of Jacob Cemetery census only, tier S, never forced into a building footprint
- 89001675 Devils Lake Commercial District — status unmatched, held: district: Devils Lake Commercial District census only, never forced into a building footprint
