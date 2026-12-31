# Teller County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-teller-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 11 · sculpt scripts: 5 · census refs without sculpt: 6
- Index counts: `{"entries": 11, "finished": 0, "held": 5, "queued": 0, "unmatched": 6, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [80000929](80000929/README.md) | Victor Hotel | Victor | `edc4a57a-a916-4746-b086-8ded0fa6afac` | held | HELD | 2.7 |
| [81000105](81000105/README.md) | Hornbek House | Florissant | `426fbd56-8af5-483c-80bf-130d46fbe63f` | held | HELD | 3.1 |
| [84000897](84000897/README.md) | Goldfield City Hall and Fire Station | Goldfield | `40fba90b-9deb-4816-928a-c86b3e08a28c` | held | HELD | 2.7 |
| [84000899](84000899/README.md) | Midland Terminal Railroad Depot | Victor | `8ce365a1-1f11-4768-9d9e-2922e975276e` | held | HELD | 3.3 |
| [90001503](90001503/README.md) | Florissant School | Florissant | `cf2d12ff-bbfb-4f54-9e38-1c1bd8507e64` | held | HELD | 2.6 |

## Census refs without a sculpt script yet

- 100008724 Crystola Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 66000939 Cripple Creek Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85001463 Victor Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 93000054 Stratton's Independence Mine and Mill — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97000029 Twin Creek Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 98001091 Manitou Experimental Forest Station — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
