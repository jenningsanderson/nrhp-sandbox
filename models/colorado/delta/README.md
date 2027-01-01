# Delta County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-delta-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 16 · sculpt scripts: 12 · census refs without sculpt: 4
- Index counts: `{"entries": 16, "finished": 6, "held": 6, "queued": 1, "unmatched": 3, "publishableRefs": 6}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [04001110](04001110/README.md) | Mathews House | Paonia | `d16ba4d7-8676-4065-8955-bff2c535e353` | finished | PASS | 3.6 |
| [05001507](05001507/README.md) | First Presbyterian Church of Eckert | Eckert | `370f843f-6b2c-43f8-8623-31dbff7ef438` | held | HELD | 3.2 |
| [09000853](09000853/README.md) | Hotchkiss Methodist Episcopal Church | Hotchkiss | `c43de600-0247-4563-8740-19698d91e05e` | finished | PASS | 4.2 |
| [11000218](11000218/README.md) | Paonia First Christian Church | Paonia | `6ada2e42-2f30-475b-85f0-86d38ba1df21` | held | HELD | 3.4 |
| [15000780](15000780/README.md) | Bross Hotel | Paonia | `489d2a00-9623-4dc8-9057-86ac90d80144` | held | HELD | 3.2 |
| [84000802](84000802/README.md) | Hotchkiss Hotel | Hotchkiss | `aa0a8e88-4d59-4356-9074-828a563c3ae2` | finished | PASS | 4.0 |
| [86000173](86000173/README.md) | US Post Office and Federal Building--Delta Main | Delta | `6e3e26a5-956b-4a67-bea8-ce6acff1f6ab` | finished | PASS | 3.8 |
| [89001746](89001746/README.md) | Curtis Hardware Store | Paonia | `23a92064-7bc6-4555-98c9-8fa5276f55d0` | finished | PASS | 3.8 |
| [91000069](91000069/README.md) | First Methodist Episcopal Church of Delta | Delta | `1c0e97dd-7a78-4278-adb1-df34bd199129` | held | HELD | 2.8 |
| [93000575](93000575/README.md) | Egyptian Theater | Delta | `be10ffe1-569b-4d42-b1fc-402f88f3dc97` | held | HELD | 3.2 |
| [93000577](93000577/README.md) | Delta County Bank Building | Delta | `9407ead1-9e94-4a4f-b1b4-e11a7d88891a` | finished | PASS | 3.8 |
| [97001280](97001280/README.md) | Stolte House | Cedaredge | `3e4e329f-50d1-4461-bc7c-355a790962cb` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 00000367 Surface Creek Livestock Company Silos — status unmatched, held: structure: tier S, never forced into a building footprint
- 100010079 Delta Municipal Light & Power Plant — status queued, held: matched strong candidate, sculpt queued (wave continues); identity/evidence check at sculpt time
- 11000900 Hotchkiss Homestead — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 95001245 Garnethurst — status unmatched, held: no defensible footprint: nearest candidate 15.7m score 24.3
