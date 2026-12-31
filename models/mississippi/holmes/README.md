# Holmes County, Mississippi — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `mississippi-holmes-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 11 · sculpt scripts: 7 · census refs without sculpt: 4
- Index counts: `{"entries": 11, "finished": 2, "held": 5, "queued": 0, "unmatched": 4, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02000210](02000210/README.md) | Acona Church, Cemetery, and School | Lexington | `9a972115-614c-4cc9-85cb-1f0123ecb180` | held | HELD | 3.2 |
| [15000988](15000988/README.md) | Durant Illinois Central Railroad Depot | Durant | `ce7c7118-86fa-4a80-874e-7060f2373a10` | held | HELD | 3.4 |
| [70000318](70000318/README.md) | Eureka Masonic College | Richland | `d64e170b-66ec-4d4d-95a2-57c6e00e34ca` | held | HELD | 3.2 |
| [79001315](79001315/README.md) | Tye House | Pickens | `79685cc5-bc57-4d97-ae19-6d902cb14eb6` | finished | PASS | 3.6 |
| [80002249](80002249/README.md) | Clark, Mollie, House | Pickens | `3d960bbe-89c1-48db-955d-bfb020788711` | finished | PASS | 3.6 |
| [85002721](85002721/README.md) | Clifton Plantation House | Howard | `50d385a1-4bc4-4094-9f08-c085675a6f5e` | held | HELD | 3.0 |
| [99001360](99001360/README.md) | Noel, Gov. Edmund F., House | Lexington | `eebf3e93-28b9-4bb2-b334-a7f7ff14f464` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 01000754 Lexington Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 93000646 West Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94001301 Holmes County Courthouse Complex — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97000769 Holmes County State Park — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
