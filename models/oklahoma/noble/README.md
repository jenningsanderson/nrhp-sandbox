# Noble County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-noble-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 13 · sculpt scripts: 8 · census refs without sculpt: 5
- Index counts: `{"entries": 13, "finished": 1, "held": 7, "queued": 0, "unmatched": 5, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [79002003](79002003/README.md) | First National Bank and Trust Company Building | Perry | `61d7aa3c-ee18-48f8-99ab-0dd2da9165a1` | held | HELD | 2.6 |
| [79002004](79002004/README.md) | Wolleson--Nicewander Building | Perry | `9f004852-d6a4-432f-a033-20546a12a8c1` | held | HELD | 2.8 |
| [84003357](84003357/README.md) | Morrison Baptist Church | Morrison | `01e88bf9-d24a-4576-87df-0d40f255af1d` | held | HELD | 3.2 |
| [84003361](84003361/README.md) | Noble County Courthouse | Perry | `2b87ca19-f229-4ef9-b171-b01d9b50b2f0` | held | HELD | 3.1 |
| [84003365](84003365/README.md) | Renfrow Building | Billings | `610c50f0-67d3-4d5f-a494-a56252b6a45e` | held | HELD | 2.7 |
| [84003373](84003373/README.md) | Renfrow House | Billings | `4ddce8a8-a1ab-4dd9-90f3-88407df98989` | finished | PASS | 3.6 |
| [88001362](88001362/README.md) | Perry Armory | Perry | `1019d5a8-b6d8-4a2a-88af-5f9784f03db2` | held | HELD | 3.1 |
| [96000492](96000492/README.md) | Sumner School | Morrison | `6303cb7e-68d3-461d-a7ac-1ab5516a2e94` | held | HELD | 3.0 |

## Census refs without a sculpt script yet

- 03000881 Perry Courthouse Square Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 07000523 Perry Lake Park — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100005861 Schultz-Neal Stone Barn — status unmatched, held: no candidate footprint within 300m of NRHP point
- 80003277 Morrison Suspension Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001361 Rein School — status unmatched, held: no defensible footprint: nearest candidate 105.8m score 0.0
