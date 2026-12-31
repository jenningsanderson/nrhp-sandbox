# Barnes County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-barnes-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 13 · sculpt scripts: 9 · packages built: 9 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 13, "finished": 5, "held": 4, "queued": 0, "unmatched": 4, "publishableRefs": 5}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03000870](03000870/README.md) | Midland Continental Railroad Depot | Wimbledon | `9c851dab-cca3-4a99-af15-66fe398d02a8` | held | HELD | 3.4 |
| [05001140](05001140/README.md) | Ladbury Church | Dazey | `1e53262c-f7bb-46b5-b448-8503bc5fbcce` | finished | PASS | 3.7 |
| [07001341](07001341/README.md) | Valley City Municipal Auditorium | Valley City | `46bab521-a603-491d-b6a3-62a519846730` | finished | PASS | 3.7 |
| [11000768](11000768/README.md) | Green Consolidated School | Valley City | `0735e390-f267-4165-a440-5e8e05c10a18` | finished | PASS | 3.5 |
| [79003724](79003724/README.md) | Valley City Carnegie Library | Valley City | `cfcf438a-9b0c-4dbd-817f-79f37d0bd092` | held | HELD | 3.3 |
| [83001926](83001926/README.md) | Rudolf Hotel | Valley City | `ccf67a97-fa6d-4dc1-955e-8e00813f01b6` | held | HELD | 3.2 |
| [85002978](85002978/README.md) | Barnes County Courthouse | Valley City | `992c6c0d-5140-4e45-b8d5-ebfc2baa5b53` | finished | PASS | 3.7 |
| [89001758](89001758/README.md) | US Post Office--Valley City | Valley City | `8218c5e8-1253-40db-b2d6-61bec5d93c74` | finished | PASS | 3.5 |
| [92001605](92001605/README.md) | All Saints' Episcopal Church | Valley City | `3b140b27-82fe-4598-af3c-5fb74e0f5635` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

- 10001195 Amphitheater and Fieldstone WPA Features at Valley City Pioneer Park — status unmatched, held: object: tier S/object, amphitheater/WPA features census only
- 13000452 Alderman School District No. 78 — status unmatched, held: unmatched tier B: 18x40ft schoolhouse absent from Overture near point (nearest 68m farm-scale); no defensible footprint
- 95000049 State Normal School at Valley City Historic District — status unmatched, held: district: census only, contributing campus buildings not individually modelled
- 97000169 West Park Bridge — status unmatched, held: structure: tier S, never forced into a building footprint (bridge)
