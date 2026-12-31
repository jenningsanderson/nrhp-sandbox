# Sitka County, Alaska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `alaska-sitka-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 22 · sculpt scripts: 16 · packages built: 16 · package failures: 0 · census refs without sculpt: 6
- Index counts: `{"entries": 22, "finished": 2, "held": 14, "queued": 0, "unmatched": 6, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100010895](100010895/README.md) | Sitka Woman's Club Building | Sitka | `0301fe7b-ecda-422a-9d1d-b863abe4a45f` | held | HELD | 2.6 |
| [66000025](66000025/README.md) | Russian Bishop's House | Sitka | `1196750a-2e0a-4dc4-8259-80a12e75625d` | finished | PASS | 3.5 |
| [66000165](66000165/README.md) | St. Michael's Cathedral | Sitka | `412e05e4-8b6e-413f-ab0d-56932b875f25` | held | HELD | 3.1 |
| [72000192](72000192/README.md) | Alaska Native Brotherhood Hall | Sitka | `8971e50a-26d4-414a-b51b-4301885205f7` | held | HELD | 3.0 |
| [72000193](72000193/README.md) | Sheldon Jackson School | Sitka | `cdddb33d-89ec-4eb7-9c6f-c2390519922a` | held | HELD | 3.0 |
| [77000224](77000224/README.md) | Emmons House | Sitka | `95be99f4-af0b-4b02-822f-ccf64cc851eb` | held | HELD | 3.0 |
| [77000226](77000226/README.md) | Mills, W. P., House | Sitka | `c5b97ec7-22bc-4b55-b342-c7e1b2573d47` | held | HELD | 3.0 |
| [78000536](78000536/README.md) | Mills House | Sitka | `8dc59c66-0e5c-4498-8651-028dbb41b647` | held | HELD | 3.2 |
| [78000537](78000537/README.md) | See House | Sitka | `6b17d76a-a64e-4bff-8996-86d2dea1c760` | held | HELD | 2.9 |
| [78000538](78000538/README.md) | St. Peter's Church | Sitka | `86e94b10-1767-443d-92eb-38a6ac25e039` | held | HELD | 3.3 |
| [79000412](79000412/README.md) | Cable House and Station | Sitka | `43aefc77-5731-49b1-a75f-f474f5434718` | held | HELD | 3.3 |
| [79000413](79000413/README.md) | Sitka Pioneers' Home | Sitka | `20703ef7-4ec6-4e67-829f-d2269c6d440e` | held | HELD | 2.9 |
| [86003234](86003234/README.md) | US Coast Guard and Geodetic Survey Seismological and Geomagnetic House | Sitka | `9b82be41-78e2-40e9-96c1-cf5512fc8d85` | finished | PASS | 3.6 |
| [87001282](87001282/README.md) | Russian-American Building No. 29 | Sitka | `72c2da09-8efd-4948-ba07-0a928875c47b` | held | HELD | 3.2 |
| [92000404](92000404/README.md) | Hanlon--Osbakken House | Sitka | `93870937-3758-4f09-99a5-bdb05044613e` | held | HELD | 2.9 |
| [97001584](97001584/README.md) | Sitka US Post Office and Court House | Sitka | `006c8eab-af79-459b-bc29-bac5b7ba6d94` | held | HELD | 3.3 |

## Census refs without a sculpt script yet

- 12000057 Sitka National Cemetery — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000162 American Flag Raising Site — status unmatched, held: site: tier S, never forced into a building footprint
- 66000164 Sitka National Historical Park — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000166 Old Sitka Site — status unmatched, held: site: tier S, never forced into a building footprint
- 86003559 Sitka Naval Operating Base and US Army Coastal Defenses — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92000402 Murray Apartments and Cottages — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
