# Okmulgee County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-okmulgee-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 23 · sculpt scripts: 16 · census refs without sculpt: 7
- Index counts: `{"entries": 23, "finished": 3, "held": 13, "queued": 0, "unmatched": 7, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100012339](100012339/README.md) | Haygood-Shephard American Legion Post 103 | Okmulgee | `63a73812-bf92-47ef-9ee0-2af10081acfc` | held | HELD | 3.2 |
| [100012564](100012564/README.md) | First Presbyterian Church | Henryetta | `e4e1d4c9-bcbc-4a93-83f8-c79b72fccd85` | held | HELD | 3.3 |
| [14001032](14001032/README.md) | Kennedy Mansion | Okmulgee | `e334968b-2f4b-4b6d-ba7e-bb31730dc7f5` | held | HELD | 3.1 |
| [66000632](66000632/README.md) | Creek National Capitol | Okmulgee | `c8a2d3eb-a0ae-43eb-a97a-1b121a45432e` | held | HELD | 3.1 |
| [72001075](72001075/README.md) | Nuyaka Mission | Okmulgee | `12305096-adcc-4bcd-b0ec-8945563ad333` | held | HELD | 3.1 |
| [81000465](81000465/README.md) | Wilson School | Henryetta | `db9d4ec9-b8f7-4b78-9389-c689e3c72ba3` | held | HELD | 3.2 |
| [83002110](83002110/README.md) | Henry, Hugh, House | Henryetta | `ca6b7344-2b05-4da0-9792-6759ba95a723` | held | HELD | 3.3 |
| [83002111](83002111/README.md) | Okmulgee Public Library | Okmulgee | `6b718176-7a47-4436-a5ac-2f84618d7fe4` | held | HELD | 3.1 |
| [83002112](83002112/README.md) | St. Anthony's Catholic Church | Okmulgee | `0ff69c18-b87e-4919-9a8e-566b65c9ec22` | held | HELD | 3.5 |
| [84000306](84000306/README.md) | Eastside Baptist Church | Okmulgee | `ed86fec5-81af-4361-a4ec-19fb2244cae0` | held | HELD | 3.3 |
| [84000307](84000307/README.md) | First Baptist Central Church | Okmulgee | `8c7e3903-0c4a-4adb-be3a-7b957e810d4c` | finished | PASS | 3.6 |
| [84003387](84003387/README.md) | Okmulgee Colored Hospital | Okmulgee | `1388ff1f-9078-4995-a270-890f7bc249d3` | held | HELD | 3.2 |
| [84003390](84003390/README.md) | Okmulgee County Courthouse | Okmulgee | `83494df4-f0b3-4a6c-845f-0c10019c1c61` | finished | PASS | 3.6 |
| [91000311](91000311/README.md) | Severs Block | Okmulgee | `4fa8f0a7-f6c8-403a-a268-b72267688a27` | held | HELD | 3.2 |
| [98001589](98001589/README.md) | Okmulgee Armory | Okmulgee | `51389ab6-58a4-4a83-8746-6aaa6e5cc16a` | held | HELD | 3.2 |
| [98001590](98001590/README.md) | Okmulgee Stock Pavilion | Okmulgee | `af79d2da-c74f-41d9-8183-a964e3dab3ab` | finished | PASS | 3.5 |

## Census refs without a sculpt script yet

- 06001115 Nichols Park — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100002219 Okmulgee Country Club and Golf Course — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100009891 Grayson Jail — status unmatched, held: no defensible footprint: nearest candidate 240.3m score 0.0
- 76001573 Isparhecher House and Grave — status unmatched, held: no defensible footprint: nearest candidate 209.5m score 0.0
- 92001693 Okmulgee Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 98001588 Harmon Athletic Field — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 98001591 Lake Okmulgee Dam Spillway Cascade — status unmatched, held: structure: tier S, never forced into a building footprint
