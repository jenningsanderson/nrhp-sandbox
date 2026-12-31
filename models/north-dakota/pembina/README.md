# Pembina County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-pembina-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 12 · sculpt scripts: 9 · packages built: 9 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 12, "finished": 3, "held": 6, "queued": 0, "unmatched": 3, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [10000266](10000266/README.md) | Walla Theater | Walhalla | `0a720eb2-ce2d-4ffc-b8e5-3ecead3408cb` | held | HELD | 3.0 |
| [100004714](100004714/README.md) | Icelandic Evangelical Lutheran Church | Pembina | `56ac817a-1a79-4e53-8b94-9e3794c76e1f` | finished | PASS | 3.9 |
| [13000862](13000862/README.md) | Vikur Lutheran Church at Mountain | Mountain | `bf09cd4f-b9f9-44a9-a76c-11ef83a31042` | held | HELD | 3.7 |
| [75001305](75001305/README.md) | Gingras House and Trading Post | Walhalla | `3b754a40-2e29-470f-a09b-c7548ef962d1` | held | HELD | 3.3 |
| [79001773](79001773/README.md) | Drayton United Methodist Church | Drayton | `6389042d-4c00-4065-b2f4-7d55f5c6a1f8` | finished | PASS | 3.5 |
| [80002923](80002923/README.md) | Pembina County Courthouse | Cavalier | `77bd2a51-8ba7-49c7-8d9d-7862f5f38c48` | finished | PASS | 3.6 |
| [80004544](80004544/README.md) | O'Connor House | St. Thomas | `fc3a3109-2975-4f1a-8680-97dc93a6d823` | held | HELD | 3.4 |
| [89001755](89001755/README.md) | US Customs House and Post Office--Pembina | Pembina | `2deb3442-8b53-4933-be0c-d5b5401cee23` | held | HELD | 3.2 |
| [94001075](94001075/README.md) | Grace Episcopal Church | Pembina | `4a317b2f-c00c-4d9f-b5f4-9e812a6b824c` | held | HELD | 3.3 |

## Census refs without a sculpt script yet

- 08000232 Gunlogson Farmstead Historic Site — status unmatched, held: unmatched tier B: farmstead complex, principal house (approx 21x26ft) has no defensible footprint near point; nearest barn-scale footprint 93m
- 100001744 Dease-Martineau House, Trading Post, and Oxcart Trail Segments — status unmatched, held: district: census only (house/trading post/oxcart trail segments)
- 97000507 Crystal Bridge — status unmatched, held: structure: tier S, never forced into a building footprint (bridge)
