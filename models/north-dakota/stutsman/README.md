# Stutsman County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-stutsman-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 11 · sculpt scripts: 8 · packages built: 8 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 11, "finished": 5, "held": 3, "queued": 0, "unmatched": 3, "publishableRefs": 5}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02000474](02000474/README.md) | Franklin School | Jamestown | `eba372f4-d7a7-41de-b733-171992c684f2` | finished | PASS | 3.5 |
| [76001356](76001356/README.md) | Stutsman County Courthouse and Sheriff's Residence/Jail | Jamestown | `da286ce2-d1bd-46f2-83c9-da64ef82ea2f` | held | HELD | 3.2 |
| [77001030](77001030/README.md) | Voorhees Chapel | Jamestown | `f4abebe3-f248-4af5-bf7d-e0e6afe8207e` | finished | PASS | 3.5 |
| [80004545](80004545/README.md) | Dickey, Alfred E., Free Library | Jamestown | `4f05c1ea-c298-4afc-ac1b-af0e11b81cee` | finished | PASS | 3.7 |
| [82001346](82001346/README.md) | St. James Catholic Church | Jamestown | `e9646666-beca-4252-a8d9-5f734a4adbee` | finished | PASS | 3.7 |
| [86000080](86000080/README.md) | Seiler Building | Jamestown | `5510cad3-5b3f-46dc-8dc3-cb962c3ec55c` | held | HELD | 3.2 |
| [86000871](86000871/README.md) | Elizabeth Apartments | Jamestown | `fc05f464-1971-469b-b46e-a28600ac0fa7` | finished | PASS | 3.7 |
| [92001606](92001606/README.md) | Grace Episcopal Church | Jamestown | `3112c4eb-deb2-421b-b918-19cd5e3c4dbc` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 03001545 Brown, Stephen William, Stone House — status unmatched, held: unmatched tier B: no defensible Overture footprint near point (nearest candidates 230m+, farm cluster ambiguous); 24x34ft stone blocks not identifiable
- 88000987 Jamestown Historic District — status unmatched, held: district: census only, contributing buildings not individually modelled
- 97000194 Midland Continental Overpass — status unmatched, held: structure: tier S, never forced into a building footprint (overpass)
