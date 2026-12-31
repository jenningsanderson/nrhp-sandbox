# San Miguel County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-san-miguel-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 9 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 9, "finished": 0, "held": 4, "queued": 1, "unmatched": 4, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [09000267](09000267/README.md) | Lewis Mill | Telluride | `5dcb4679-8126-4cb9-936e-b733bbeea306` | held | HELD | 3.0 |
| [10000035](10000035/README.md) | Valley View Leasing and Mining Company Mill | Ophir | `0fa39977-1b9f-4115-9f18-c3d5f1d7e6ca` | held | HELD | 3.2 |
| [100009563](100009563/README.md) | Ruble-Orendorf Mercantile | Norwood | `252cf47c-18fc-4eae-9ec2-f24360db2959` | held | HELD | 2.2 |
| [79000621](79000621/README.md) | Smuggler-Union Hydroelectric Power Plant | Telluride | `47a16e0e-45b8-410c-a5dd-1e99862aaf75` | held | HELD | 2.6 |

## Census refs without a sculpt script yet

- 03000777 Rio Grande Southern Railroad Trout Lake Water Tank — status unmatched, held: structure: tier S, never forced into a building footprint
- 05000214 Fort Peabody — status unmatched, held: site: tier S, never forced into a building footprint
- 100009310 Bachelor Mine — status unmatched, held: site: tier S, never forced into a building footprint
- 100011728 Burro Mine Complex — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000256 Old Bank of Telluride Building — status queued, held: matched strong candidate, sculpt queued (wave continues); identity/evidence check at sculpt time
