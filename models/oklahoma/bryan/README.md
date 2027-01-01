# Bryan County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-bryan-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 15 · sculpt scripts: 7 · census refs without sculpt: 8
- Index counts: `{"entries": 15, "finished": 0, "held": 7, "queued": 0, "unmatched": 8, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [76001556](76001556/README.md) | Oklahoma Presbyterian College | Durant | `b0b522df-d1e2-480b-b2aa-18f9f7f2bae1` | held | HELD | 2.8 |
| [82003668](82003668/README.md) | Wilson, J. L., Building | Durant | `b6be3cc9-6f3d-44a7-8a03-9d7c5f92806f` | held | HELD | 2.4 |
| [84002974](84002974/README.md) | Bryan County Courthouse | Durant | `23f337de-e818-40c1-8e81-5e3af2f845a4` | held | HELD | 2.3 |
| [88001374](88001374/README.md) | Lee, Robert E., School | Durant | `85e176f6-8afc-4e0e-a950-01aff85f4f41` | held | HELD | 2.5 |
| [88001375](88001375/README.md) | Williams, Robert Lee, Public Library | Durant | `0ba0d622-1536-471f-b409-988496dce521` | held | HELD | 2.5 |
| [88001376](88001376/README.md) | Caddo Community Building | Caddo | `b38f1da2-d31d-4ce1-92b8-c5c070c6aea6` | held | HELD | 3.2 |
| [88001377](88001377/README.md) | Roberta School Campus | Durant | `331ee824-4634-4dc4-9960-9577a33c2ceb` | held | HELD | 2.7 |

## Census refs without a sculpt script yet

- 07000517 Durant Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000626 Fort Washita — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 71000659 Fort McCulloch — status unmatched, held: site: tier S, never forced into a building footprint
- 72001055 Bloomfield Academy Site — status unmatched, held: site: tier S, never forced into a building footprint
- 72001056 Armstrong Academy Site — status unmatched, held: site: tier S, never forced into a building footprint
- 72001057 Colbert's Ferry Site — status unmatched, held: site: tier S, never forced into a building footprint
- 72001058 Carriage Point — status unmatched, held: site: tier S, never forced into a building footprint
- 72001059 Nail's Station — status unmatched, held: site: tier S, never forced into a building footprint
