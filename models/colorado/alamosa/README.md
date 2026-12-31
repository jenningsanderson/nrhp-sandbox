# Alamosa County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-alamosa-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 16 · sculpt scripts: 11 · census refs without sculpt: 5
- Index counts: `{"entries": 16, "finished": 0, "held": 11, "queued": 0, "unmatched": 5, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000003](00000003/README.md) | Husung Hardware | Alamosa | `bd736a65-67e9-4f1b-b6eb-90d90e6d3c98` | held | HELD | 3.0 |
| [03000285](03000285/README.md) | St. Thomas Episcopal Church | Alamosa | `92929703-90d9-4231-9cb0-8eae567eabef` | held | HELD | 2.8 |
| [05000425](05000425/README.md) | First Baptist Church | Alamosa | `a0af115e-f26d-4b66-9c86-86d91d65de5a` | held | HELD | 3.0 |
| [05001597](05001597/README.md) | Howard Store | Hooper | `b18c8bee-f384-4bf7-a578-e7fd47ec8c4c` | held | HELD | 3.2 |
| [06000327](06000327/README.md) | Mt. Pleasant School | Alamosa | `e835eee2-a297-4e60-aac3-f05119838fab` | held | HELD | 3.0 |
| [09000544](09000544/README.md) | Alamosa Post Office | Alamosa | `728d7805-8d94-44af-8580-283246f93bd0` | held | HELD | 2.8 |
| [93000034](93000034/README.md) | Denver and Rio Grande Railroad Depot | Alamosa | `438b5bbf-325a-461d-ba14-918fa717c87f` | held | HELD | 3.0 |
| [93000199](93000199/README.md) | Zapata Ranch Headquarters | Mosca | `23e05d9e-23a6-4a53-96d6-2bf8780abb95` | held | HELD | 2.6 |
| [95001149](95001149/README.md) | Alamosa County Courthouse | Alamosa | `235a7bf8-498b-44ac-b18d-13c3551a4b99` | held | HELD | 2.7 |
| [98000855](98000855/README.md) | Sacred Heart Catholic Church | Alamosa | `d60b7900-a0bb-4a6f-8004-10b3f9837983` | held | HELD | 2.8 |
| [99000446](99000446/README.md) | American National Bank Building | Alamosa | `97e6b56c-f259-4589-9841-d57a7f323d34` | held | HELD | 3.3 |

## Census refs without a sculpt script yet

- 01000230 Denver and Rio Grande Railroad Locomotive No.169 — status unmatched, held: structure: tier S, never forced into a building footprint
- 03001543 Medano Ranch Headquarters — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 03001544 Trujillo Homestead — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100012458 Alamosa Spanish Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 89001761 Superintendent's Residence, Great Sand Dunes National Monument — status unmatched, held: no defensible footprint: nearest candidate 25.6m score 14.4
