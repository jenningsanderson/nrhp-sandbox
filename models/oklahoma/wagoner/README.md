# Wagoner County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-wagoner-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 19 · sculpt scripts: 14 · census refs without sculpt: 5
- Index counts: `{"entries": 19, "finished": 3, "held": 11, "queued": 0, "unmatched": 5, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03000099](03000099/README.md) | First Presbyterian Church of Coweta | Coweta | `cae6df4a-63e9-47e3-90d9-9b414b63e460` | finished | PASS | 3.6 |
| [78002276](78002276/README.md) | Van Tuyl Homeplace | Porter | `7cb83f09-dee0-41d6-a610-c4127eb39092` | finished | PASS | 3.5 |
| [82003708](82003708/README.md) | McKinney, Collin, House | Wagoner | `0d286a6a-cd81-4629-8c14-2712df571384` | held | HELD | 3.2 |
| [82003709](82003709/README.md) | Cobb Building | Wagoner | `62a65527-636b-441c-a01e-9a012c20032a` | held | HELD | 3.2 |
| [82003710](82003710/README.md) | Gibson, John W., House | Wagoner | `63602163-75e6-4e89-8458-901df3b22deb` | held | HELD | 3.3 |
| [82003711](82003711/README.md) | McAnally, William, House | Wagoner | `859dd057-f4c6-4704-a0bb-2d734ee3cc74` | held | HELD | 3.1 |
| [82003712](82003712/README.md) | Parkinson, Amos, House | Wagoner | `8ee93625-b213-46cc-9cfd-8411ddb03ab3` | held | HELD | 3.5 |
| [82003713](82003713/README.md) | Parkinson, Frederick, House | Wagoner | `b4f4c294-f3e5-4bfa-afb6-b3582a3468b8` | held | HELD | 3.5 |
| [82003714](82003714/README.md) | St James Episcopal Church | Wagoner | `35d2c469-dbd8-4181-858f-5a9ef3fcd0c5` | held | HELD | 3.4 |
| [82003715](82003715/README.md) | Way House | Wagoner | `917fc8fa-a4b4-43f1-b5ca-7a3b3a965218` | held | HELD | 3.5 |
| [83002140](83002140/README.md) | First National Bank of Wagoner | Wagoner | `2706a827-5842-4113-83f3-46dd9fb8e9de` | held | HELD | 3.2 |
| [85001743](85001743/README.md) | Mason, A. J., Building | Tullahassee | `189da1d2-af3c-4bef-b184-2d0aae969870` | held | HELD | 3.4 |
| [85003079](85003079/README.md) | Newport Hotel and Restaurant | Wagoner | `22b4f619-83e3-4e60-8da5-a4888a99e573` | held | HELD | 3.1 |
| [94000490](94000490/README.md) | Wagoner Armory | Wagoner | `994a777e-3cf7-4971-ae42-b36591ce6d1d` | finished | PASS | 3.7 |

## Census refs without a sculpt script yet

- 12000349 Jamison Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 73001571 Koweta Mission Site — status unmatched, held: site: tier S, never forced into a building footprint
- 84003448 Miller-Washington School — status unmatched, held: no defensible footprint: nearest candidate 278.6m score 0.0
- 84003450 Red Bird City Hall — status unmatched, held: no defensible footprint: nearest candidate 212.6m score 0.0
- 92001191 Rio Grande Ranch Headquarters Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
