# Columbia County, Arkansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `arkansas-columbia-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 24 · sculpt scripts: 9 · census refs without sculpt: 15
- Index counts: `{"entries": 24, "finished": 1, "held": 8, "queued": 0, "unmatched": 15, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [13000315](13000315/README.md) | President's House | Magnolia | `f014f03b-c599-42f2-82c7-9d1f28388be8` | held | HELD | 2.6 |
| [13000316](13000316/README.md) | Rushton Clinic, The | Magnolia | `4bf1acf2-8339-49f0-a3ea-eed8312fe2eb` | held | PASS | 3.6 |
| [15000992](15000992/README.md) | Overstreet Hall | Magnolia | `3297260f-b241-40a4-b983-890ccfc1f3eb` | finished | PASS | 3.8 |
| [78000580](78000580/README.md) | Columbia County Courthouse | Magnolia | `d1d6bf29-32be-4bd5-b577-68364b00d805` | held | HELD | 3.4 |
| [82000802](82000802/README.md) | Columbia County Jail | Magnolia | `466ae57b-2ce2-4e65-81f7-1651b0e2238c` | held | HELD | 3.4 |
| [82002098](82002098/README.md) | Longino, Dr. H. A., House | Magnolia | `7b5a1a42-0cb4-4718-8abb-4e87aacd16bd` | held | HELD | 3.4 |
| [82002099](82002099/README.md) | Turner, Kate, House | Magnolia | `015ab4f2-f7a7-42a3-956f-6ac255d65509` | held | HELD | 3.0 |
| [92000955](92000955/README.md) | Couch--Marshall House | Magnolia | `e396dd24-9f42-437f-965e-34a799b0fa51` | held | HELD | 2.6 |
| [93000482](93000482/README.md) | Couch, Harvey C., School | Calhoun | `f3414118-1554-4e2d-949f-58f45836be3e` | held | PASS | 3.8 |

## Census refs without a sculpt script yet

- 05000488 Greek Amphitheatre — status unmatched, held: structure: tier S, never forced into a building footprint
- 07000472 Waldo Water Tower — status unmatched, held: structure: tier S, never forced into a building footprint
- 08000435 Magnolia Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 09001240 Cross and Nelson Hall Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100006535 McNeil Overpass — status unmatched, held: structure: tier S, never forced into a building footprint
- 100008558 Greene-Talbot-Talley Halls Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100010314 Magnesia Springs Campground — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 12001231 Dolph Camp, Bussey and Peace Halls Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 13001103 Magnolia Colored School Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 72000201 Frog Level — status unmatched, held: no defensible footprint: nearest candidate 227.1m score 0.0
- 76000395 Allen, W. H., House — status unmatched, held: no defensible footprint: nearest candidate 22.7m score 17.3
- 79000435 Old Alexander House — status unmatched, held: no candidate footprint within 300m of NRHP point
- 86003226 Ozmer House — status unmatched, held: no defensible footprint: nearest candidate 5.1m score 34.9
- 90000428 Mt. Prospect Methodist Church — status unmatched, held: no defensible footprint: nearest candidate 0.0m score 90.0
- 92001630 Smith, William H., House — status unmatched, held: no defensible footprint: nearest candidate 149.3m score 0.0
