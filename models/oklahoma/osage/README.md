# Osage County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-osage-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 23 · sculpt scripts: 18 · census refs without sculpt: 5
- Index counts: `{"entries": 23, "finished": 8, "held": 10, "queued": 0, "unmatched": 5, "publishableRefs": 8}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02000970](02000970/README.md) | Marland Filling Station | Hominy | `72e3cff5-d5d9-4075-83d6-6bab30df7f10` | held | HELD | 3.0 |
| [03001238](03001238/README.md) | Lincoln Colored School | Fairfax | `9d30a631-7224-4907-b18e-858b5f4ea02c` | finished | PASS | 3.5 |
| [74001666](74001666/README.md) | Osage Agency | Pawhuska | `0d6fb0b0-cb01-477e-99a1-cb77f19716ea` | held | HELD | 3.4 |
| [76001574](76001574/README.md) | City Hall | Pawhuska | `11ed9456-df9e-4de6-9fc2-ccdf1ca47fc7` | finished | PASS | 3.6 |
| [79002013](79002013/README.md) | Hominy Osage Round House | Hominy | `a7230d43-dee9-4c29-883d-6185e79fac86` | held | HELD | 3.0 |
| [79002014](79002014/README.md) | Blacksmith's House | Pawhuska | `e9856cdc-a21b-4154-b03c-4d9514deac5d` | finished | PASS | 3.5 |
| [79002015](79002015/README.md) | Immaculate Conception Church | Pawhuska | `2581289e-2d98-4f2c-a8a2-3d10608dbe26` | held | HELD | 3.4 |
| [81000466](81000466/README.md) | Drummond, Fred, House | Hominy | `a13a97e2-b812-45f4-8efa-a34c26f4392c` | finished | PASS | 3.7 |
| [84000311](84000311/README.md) | Bank of Bigheart | Barnsdall | `21e14632-c9e5-4d45-b1da-ccf014b8c6ed` | held | HELD | 3.5 |
| [84000314](84000314/README.md) | Bank of Burbank | Burbank | `1d778822-47ed-445b-a71c-0e65c1b2fbd3` | finished | PASS | 3.5 |
| [84000315](84000315/README.md) | Osage Bank of Fairfax | Fairfax | `55fbb2e7-2c7d-4872-885b-2bd5946f3ade` | held | HELD | 3.5 |
| [84000316](84000316/README.md) | Bank of Hominy | Hominy | `4e6945b5-5dac-4caa-881c-95fea405af2a` | held | HELD | 3.3 |
| [84003393](84003393/README.md) | First National Bank and Masonic Lodge | Fairfax | `eb28f076-af48-4b01-9e9c-f0acfc9503ff` | held | HELD | 3.2 |
| [84003395](84003395/README.md) | Osage County Courthouse | Pawhuska | `1445c393-7f0c-43f4-9339-614d0f380df3` | finished | PASS | 3.6 |
| [88001183](88001183/README.md) | Hominy School | Hominy | `48018370-8689-4d07-9c0d-e08bb1b8d857` | finished | PASS | 3.6 |
| [94000482](94000482/README.md) | Hominy Armory | Hominy | `99fbe882-3ac6-44d8-af14-aae624644aa2` | finished | PASS | 3.5 |
| [94000485](94000485/README.md) | Pawhuska Armory | Pawhuska | `a7fbda9f-6218-418c-ae8f-bb99e6281b95` | held | HELD | 3.3 |
| [97001152](97001152/README.md) | Wolverine Oil Company Drayage Barn | Avant | `c4aa0ede-bc57-44ca-a41d-b40770608128` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 01000208 Chapman--Barnard Ranch Headquarters — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 08001151 Woolaroc Ranch Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79002012 Chief Ne-Kah-Wah-She-Tun-Kah Grave and Statue — status unmatched, held: site: tier S, never forced into a building footprint
- 86002355 Pawhuska Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97001153 Barnsdall Main Street Well Site — status unmatched, held: site: tier S, never forced into a building footprint
