# Murray County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-murray-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 8, "finished": 2, "held": 2, "queued": 1, "unmatched": 3, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [05001436](05001436/README.md) | 4-H Club Building, Murray County Fairgrounds | Slayton | `27a7b0bf-7fd9-4618-8c30-d15fad4345ea` | held | HELD | 3.4 |
| [79003715](79003715/README.md) | Avoca Public School | Avoca | `4a130b01-f922-4159-962a-083feb5b762b` | finished | PASS | 3.7 |
| [79003716](79003716/README.md) | Chicago, Milwaukee, St. Paul, and Pacific Depot | Fulda | `17ba7f64-0583-4e93-8dcf-75fea147618e` | finished | PASS | 3.7 |
| [82000562](82000562/README.md) | Dinehart-Holt House | Slayton | `909bfd59-407f-41e2-a8ff-ffd0c3536c73` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

- 77000758 Chicago, St. Paul, Minneapolis, and Omaha Turntable — status unmatched, held: structure: tier S, never forced into a building footprint
- 82000563 First National Bank — status unmatched, held: no candidate footprint within 300m of NRHP point
- 89001656 Lake Shetek State Park WPA/Rustic Style Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92000777 Lake Shetak State Park WPA/Rustic Style Group Camp — status queued, held: queued complex: two-building WPA camp, no defensible single footprint
