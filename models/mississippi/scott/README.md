# Scott County, Mississippi — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `mississippi-scott-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 3 · census refs without sculpt: 3
- Index counts: `{"entries": 6, "finished": 0, "held": 3, "queued": 0, "unmatched": 3, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100001030](100001030/README.md) | Hillsboro Methodist Church and Cemetery | Hillsboro | `b522eeda-edab-450e-9e41-c8cdab9558cb` | held | HELD | 3.2 |
| [80004884](80004884/README.md) | US Post Office--Forest | Forest | `58f4f808-f4de-4808-a16b-5bc33b33e1a0` | held | HELD | 3.3 |
| [84002346](84002346/README.md) | Lake Railroad Station | Lake | `5f755a1c-db57-483e-a2cf-8751a750b510` | held | HELD | 3.1 |

## Census refs without a sculpt script yet

- 13001083 Forest Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97001436 Roosevelt State Park — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 99001283 Moore Lookout Tower — status unmatched, held: structure: tier S, never forced into a building footprint
