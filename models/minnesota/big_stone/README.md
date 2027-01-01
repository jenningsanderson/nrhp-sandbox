# Big Stone County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-big_stone-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 9 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 9, "finished": 0, "held": 5, "queued": 0, "unmatched": 4, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [10000581](10000581/README.md) | St. Pauli Norwegian Evangelical Lutheran Church | Almond Township | `01975916-82f1-4e1a-8b9c-a320a5d77d2b` | held | HELD | 2.9 |
| [85001764](85001764/README.md) | Big Stone County Courthouse | Ortonville | `7a93c033-bdbf-4b77-974d-8b7ac6fd1bd6` | held | HELD | 3.4 |
| [85001767](85001767/README.md) | Ortonville Free Library | Ortonville | `abeb128e-f4fe-4bd6-872d-9f5777c8835c` | held | HELD | 3.0 |
| [86001916](86001916/README.md) | Odessa Jail | Odessa | `da43b770-8bfd-4153-9aff-4c68f4ca58af` | held | HELD | 3.0 |
| [86002118](86002118/README.md) | Chicago, Milwaukee, St. Paul and Pacific Depot | Clinton | `571a5479-d361-4fe3-945d-82e0689a1b04` | held | PASS | 3.5 |

## Census refs without a sculpt script yet

- 04001358 Graceville Historical Marker — status unmatched, held: site: tier S, never forced into a building footprint
- 85001765 Ortonville Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85001766 Columbian Hotel — status unmatched, held: demolished/removed: burned 26 Oct 2012; nearest candidate rejected
- 85001772 District No. 13 School — status unmatched, held: removed 2025, relocated 2007 to museum grounds; no candidates at census point, no defensible footprint
