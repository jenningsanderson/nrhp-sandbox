# Juneau County, Alaska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `alaska-juneau-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 22 · sculpt scripts: 12 · packages built: 12 · package failures: 0 · census refs without sculpt: 10
- Index counts: `{"entries": 22, "finished": 4, "held": 8, "queued": 0, "unmatched": 10, "publishableRefs": 4}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000144](00000144/README.md) | MacKinnon Apartments | Juneau | `2a11e266-eb24-4c74-aa7b-24ee42502b92` | held | HELD | 3.3 |
| [06000463](06000463/README.md) | Juneau Memorial Library | Juneau | `4f64581e-871a-4feb-a113-4764f1f78246` | held | HELD | 3.1 |
| [15000070](15000070/README.md) | Rudy-Kodzoff House | Juneau | `07a316e4-f771-4c71-9b15-ed735011e539` | finished | PASS | 3.6 |
| [73000377](73000377/README.md) | St. Nicholas Russian Orthodox Church | Juneau | `9a2ff207-6733-46a6-86b8-7686b9f44972` | held | HELD | 3.4 |
| [76000359](76000359/README.md) | Alaska Governor's Mansion | Juneau | `fc23e489-6395-485e-bf58-8ece8f3b5fba` | held | HELD | 3.2 |
| [76000360](76000360/README.md) | Wickersham House | Juneau | `c3e94ff7-fb72-4be0-a9b0-06ea0899b2f1` | finished | PASS | 3.7 |
| [77000217](77000217/README.md) | Bergmann Hotel | Juneau | `723ae7ce-9be7-413d-abd9-9df7a3f54f94` | finished | PASS | 3.6 |
| [78000526](78000526/README.md) | Alaskan Hotel | Juneau | `e8fbc61e-ff5e-409b-83c4-e1e482f262d5` | held | HELD | 3.2 |
| [78000527](78000527/README.md) | Alaska Steam Laundry | Juneau | `4905cf44-c33d-4ab3-9f01-5ae93b2b6d7e` | held | HELD | 3.4 |
| [78000528](78000528/README.md) | Holy Trinity Church | Juneau | `1120ada8-f147-492e-af7d-88b6aa1d3eb1` | held | HELD | 3.5 |
| [85001275](85001275/README.md) | Valentine Building | Juneau | `e899a2c7-341f-4ed0-8973-8aa2b14fdf2b` | held | HELD | 3.4 |
| [88002534](88002534/README.md) | Mayflower School | Douglas | `1db83236-1056-4c37-b3a2-98776ca3c0b1` | finished | PASS | 3.8 |

## Census refs without a sculpt script yet

- 02001407 Sentinel Island Light Station — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 03000529 Point Retreat Light Station — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82002073 Davis, J. M., House — status unmatched, held: no defensible footprint: nearest 341m2 footprint at 28.1m is closer to the Bergmann Hotel point than to this house; identity not separable from neighboring large buildings
- 85001187 Frances House — status unmatched, held: no defensible footprint: documented 30x34ft (~95m2) house has no separate Overture footprint; nearest are merged 523m2/464m2 blocks 13-15m either side of the NRHP point
- 88000556 Twin Glacier Camp — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88001347 Fries Miners' Cabins — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92000633 Gruening, Ernest, Cabin — status unmatched, held: no defensible footprint: nearest candidate 278m away (11m2); 24x28ft cabin not in Overture near NRHP point
- 93000733 Jualpa Mining Camp — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94000603 Juneau Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 95000420 Chicken Ridge Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
