# Prowers County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-prowers-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 16 · sculpt scripts: 4 · census refs without sculpt: 12
- Index counts: `{"entries": 16, "finished": 2, "held": 2, "queued": 4, "unmatched": 8, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03001010](03001010/README.md) | Holly City Hall | Holly | `7f391d95-d81b-4873-8dc1-1f0446829bac` | held | HELD | 3.0 |
| [04000068](04000068/README.md) | Holly SS Ranch Barn | Holly | `94de2216-8104-46c7-95f2-8712f7089233` | finished | PASS | 3.6 |
| [07000344](07000344/README.md) | Holly Gymnasium | Holly | `ae26e562-358b-4756-b91c-1aade8dfd068` | finished | PASS | 3.6 |
| [95000935](95000935/README.md) | Holly Santa Fe Depot | Holly | `7327aaf8-07bd-4323-86e9-bf33c64e32ff` | held | HELD | 3.0 |

## Census refs without a sculpt script yet

- 02001138 Granada Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 04000057 Wiley Rock Schoolhouse — status queued, held: matched strong candidate, sculpt queued (wave continues); identity/evidence check at sculpt time
- 07000789 Willow Creek Park — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 09001121 Prowers Country Welfare Housing — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100004186 Atchison, Topeka and Santa Fe Railway Passenger Depot — status queued, held: matched strong candidate, sculpt queued (wave continues); identity/evidence check at sculpt time
- 100011970 Granada Historic Commercial District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78000875 Davies Hotel — status queued, held: matched strong candidate, sculpt queued (wave continues); identity/evidence check at sculpt time
- 81000186 Prowers County Building — status unmatched, held: no candidate footprint within 300m of NRHP point
- 85000224 Douglas Crossing Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 86000179 US Post Office--Lamar Main — status queued, held: matched strong candidate, sculpt queued (wave continues); identity/evidence check at sculpt time
- 94000425 Granada Relocation Center — status unmatched, held: site: tier S, never forced into a building footprint
- 99001542 Paulsen Farm — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
