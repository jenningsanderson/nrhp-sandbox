# Atoka County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-atoka-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 16 · sculpt scripts: 9 · census refs without sculpt: 7
- Index counts: `{"entries": 16, "finished": 1, "held": 8, "queued": 0, "unmatched": 7, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100008767](100008767/README.md) | Claud Collier Chevrolet & Buick Company | Atoka | `3076b063-1d92-41da-9580-4bd64c2c450d` | held | HELD | 2.4 |
| [16000369](16000369/README.md) | Dunbar School | Atoka | `019e0b0e-9143-4e31-93ae-bd8106443d83` | finished | PASS | 3.6 |
| [79001984](79001984/README.md) | Indian Citizen Building | Atoka | `f09ca466-f7f0-4153-8261-d7087db7581b` | held | HELD | 2.7 |
| [80003250](80003250/README.md) | First Methodist Church Building | Atoka | `1277e7fc-82be-462d-8211-a8d52e991ac8` | held | HELD | 3.0 |
| [80003251](80003251/README.md) | Masonic Temple | Atoka | `0ef4d286-40cf-4000-aab4-3b4c62f257a7` | held | HELD | 2.7 |
| [80003252](80003252/README.md) | Old Atoka State Bank | Atoka | `4001ed9b-e682-4762-a462-adb734d90990` | held | HELD | 2.9 |
| [80003253](80003253/README.md) | Pioneer Club | Atoka | `7ab82320-5bb8-498e-81e1-f961a267d1cd` | held | HELD | 2.6 |
| [80003254](80003254/README.md) | Ralls, Joe, House | Atoka | `0a650cc7-fea1-4a39-ab5d-6781be75a6ad` | held | HELD | 3.0 |
| [88001372](88001372/README.md) | Atoka Armory | Atoka | `3636b111-f50e-4496-9e8c-a17c4f9104a6` | held | HELD | 2.7 |

## Census refs without a sculpt script yet

- 07000914 First Presbyterian Church — status unmatched, held: no defensible footprint: nearest candidate 18.5m score 21.5
- 72001050 Boggy Depot Site — status unmatched, held: site: tier S, never forced into a building footprint
- 72001051 Middle Boggy Battlefield Site and Confederate Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 72001052 LeFlore, Capt. Charles, House — status unmatched, held: no defensible footprint: nearest candidate 72.0m score 0.0
- 72001053 First Oil Well in Oklahoma — status unmatched, held: site: tier S, never forced into a building footprint
- 72001054 Waddell's Station Site — status unmatched, held: site: tier S, never forced into a building footprint
- 80003256 Billy, Isaac, Homestead and Family Cemetery — status unmatched, held: no candidate footprint within 300m of NRHP point
