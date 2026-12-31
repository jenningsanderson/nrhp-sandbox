# Navajo County, Arizona — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `arizona-navajo-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 46 · sculpt scripts: 17 · packages built: 17 · package failures: 0 · census refs without sculpt: 29
- Index counts: `{"entries": 46, "finished": 2, "held": 15, "queued": 0, "unmatched": 29, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02000419](02000419/README.md) | Wigwam Village | Holbrook | `87a8a44c-8055-42cb-9b3b-b678116d04bf` | held | PASS | [{'label': 'Final', 'scores': '4/3/4/4/3 = 3.60'}] |
| [02001383](02001383/README.md) | Hubbell, Lorenzo, Trading Post and Warehouse | Winslow | `52866568-ccf0-4b37-a698-965ad23dbbba` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}] |
| [04000136](04000136/README.md) | Palmer, Jordan, House | Taylor | `85467d5e-1577-4472-9eeb-b11d8ac2c608` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}] |
| [04000137](04000137/README.md) | Brimhall, Norman, House | Taylor | `7108a805-c024-4e4a-a0d3-79ba97b1a1d8` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/3 = 3.20'}] |
| [04000138](04000138/README.md) | Standifird, Aquilla, House | Taylor | `331fe7bb-4e73-4ad7-a256-f589510dbfb7` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}] |
| [04000139](04000139/README.md) | Palmer, A.Z., House | Taylor | `8f6dd571-f8ab-4def-8271-bfc5fa47eaca` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/4/3 = 3.40'}] |
| [100012635](100012635/README.md) | Quinn Cabin | Lakeside | `6f2508ac-ba35-4b79-bff4-7a487228efdf` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [71000113](71000113/README.md) | Flake, James M., House | Snowflake | `568018fa-3ece-40e0-b1ab-acda8fe5ba88` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/4/2 = 3.20'}] |
| [71000114](71000114/README.md) | Smith, Jesse N., House | Snowflake | `92ea8c15-6131-4914-bee8-cb7948208018` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}] |
| [78000556](78000556/README.md) | Navajo County Courthouse | Holbrook | `50a7fd19-c522-4b79-b0c7-16670bcefc4b` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}] |
| [79000420](79000420/README.md) | Shumway School | Shumway | `43ab4e1e-1450-4a51-94a2-68e9499a76b4` | finished | PASS | 3.8 |
| [80000768](80000768/README.md) | Freeman, John A., House | Snowflake | `ff3ece0f-0cc7-4b2d-9f38-6b0d5339e4f0` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}] |
| [80000769](80000769/README.md) | Hulet, John R., House | Snowflake | `5735b4b4-daec-4113-8f0f-a981a48c3feb` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/4/4 = 3.80'}] |
| [80000770](80000770/README.md) | Snowflake Stake Academy Building | Snowflake | `c0d9ca49-8750-47ac-a08c-b7bd75da1318` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [82001621](82001621/README.md) | Stinson-Flake House | Snowflake | `f59e5f36-f446-4fc4-9b35-9de953501191` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [97000368](97000368/README.md) | Ellsworth, Abner, House | Show Low | `9659988e-d78d-4a14-aa3f-7f1d9d2e68fd` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}] |
| [97001210](97001210/README.md) | Arizona Rancho | Holbrook | `9a493124-222f-4b37-8e84-9455c3970c63` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}] |

## Census refs without a sculpt script yet

- 01001301 Pinedale Elementary School — status unmatched, held: no defensible footprint: nearest candidate 238.6m, school not in candidate set
- 02000012 Winslow Commercial Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 02000126 Lower Cibecue Lutheran Mission — status unmatched, held: no defensible footprint: nearest 46.6m beyond assumptive rule, no convergence
- 100008194 Winslow Municipal Airport Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000188 Old Oraibi — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 75000170 Agate House Pueblo — status unmatched, held: site: tier S, never forced into a building footprint
- 76000377 Fort Apache Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78000557 Inscription Rock — status unmatched, held: site: tier S, never forced into a building footprint
- 78000558 Brigham City — status unmatched, held: fort/ruin complex 37 contributing, site-like, census only
- 83003454 Chevelon Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 86000362 Sapp, Sidney, House — status unmatched, held: no defensible footprint: nearest 296.3m, possibly demolished/mislocated
- 87002454 Deer Springs Lookout Complex — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001610 Winslow Underpass — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001611 Winslow Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001612 Cedar Canyon Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001613 Corduroy Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001630 Woodruff Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001633 St. Joseph Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001678 Jack's Canyon Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001685 Holbrook Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001686 Holbrook Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001687 Lithodendron Wash Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001688 Little Lithodendron Wash Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 89000296 Winslow Residential Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 89000316 Winslow Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92000256 La Posada Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 93000510 Pinedale Ranger Station — status unmatched, held: no candidate footprint returned
- 97000041 South Central Avenue Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 98000261 Snowflake Townsite Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
