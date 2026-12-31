# Bristol Bay County, Alaska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `alaska-bristol-bay-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 8, "finished": 1, "held": 2, "queued": 0, "unmatched": 5, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [80000749](80000749/README.md) | St. Nicholas Chapel | Ekuk | `a6e1296f-b57a-4c7e-beca-268c4145eeb8` | finished | PASS | 3.9 |
| [80000751](80000751/README.md) | St. Nicholas Chapel | Nondalton | `356541c7-7aa4-4de8-a74d-5a60a019337a` | held | HELD | 3.2 |
| [80000755](80000755/README.md) | Elevation of Holy Cross Church | South Naknek | `79e9a97d-b401-4a10-94f3-b1589e91eab7` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 100006826 APA's Diamond NN Cannery — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80000752 Transfiguration of Our Lord Chapel — status unmatched, held: cluster of small unnamed sheds 25-30 m from NRHP point, none name/dimension-convergent; chapel footprint not identifiable
- 80000753 St. Nicholas Chapel — status unmatched, held: nearest candidate 50.5 m, unnamed, no name/address/dimension convergence; not defensible
- 80000754 St. Nicholas Church — status unmatched, held: no candidate footprint near NRHP point in Overture 2026-12-16.0
- 85000187 Fure's Cabin — status unmatched, held: no candidate footprint near NRHP point in Overture 2026-12-16.0 (remote Katmai cabin)
