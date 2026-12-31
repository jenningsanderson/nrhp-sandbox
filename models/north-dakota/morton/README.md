# Morton County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-morton-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 11 · sculpt scripts: 8 · packages built: 8 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 11, "finished": 3, "held": 5, "queued": 0, "unmatched": 3, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00001642](00001642/README.md) | German Evangelical St. Johns Church--Deutsche Evangelische St. Johannes Kirche | Hebron | `cdc815b7-8a3c-4776-a527-6b50b42d9f19` | held | HELD | 3.0 |
| [100001364](100001364/README.md) | Mandan High School | Mandan | `b848b079-d349-4dff-b6dc-c561de14bb6d` | held | HELD | 2.9 |
| [14000335](14000335/README.md) | Hotel Brown | Flasher | `11c2b01d-55f0-4d64-aff9-41832ecdc40a` | held | HELD | 3.1 |
| [80002921](80002921/README.md) | Welsh House | Mandan | `035500bb-d817-4a6e-b49a-d3c4bc2126d1` | held | HELD | 3.3 |
| [83001938](83001938/README.md) | Lewis and Clark Hotel | Mandan | `33359763-dce2-445a-9852-97a21ab2f7ce` | finished | PASS | 3.6 |
| [92000587](92000587/README.md) | Dunlap, Stuart, House | Mandan | `43ec4dde-79db-45f5-a3cf-314f0f688e64` | finished | PASS | 3.5 |
| [93001550](93001550/README.md) | Rehm, Louis, Barn | Hebron | `6268a437-5bda-43ab-b7a3-76f63b12be8b` | held | HELD | 3.1 |
| [95001550](95001550/README.md) | Sunnyside Farm Barn | Mandan | `2a9e2bc4-6edb-499e-9855-64b2e397e410` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 80002920 Huff State Historic Site (32MO11) — status unmatched, held: site: tier S, census only (Huff State Historic Site)
- 85000341 Mandan Commercial Historic District — status unmatched, held: district: census only, contributing buildings later (Mandan Commercial Historic District)
- 95001549 State Training School Historic District — status unmatched, held: district: census only, contributing buildings later (State Training School Historic District)
