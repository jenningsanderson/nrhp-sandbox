# Adair County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-adair-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 7 · packages built: 7 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 8, "finished": 0, "held": 5, "queued": 0, "unmatched": 3, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100011921](100011921/README.md) | Tastee-Freez Drive In and Dairy Store | Greenfield | `3ee979b3-096b-4a39-8d4e-455b6d35686c` | held | HELD | 2.7 |
| [10001203](10001203/README.md) | Adair County Democrat--Adair County Free Press Building | Greenfield | `c1c2e5c0-d41c-4670-88b4-3a37bb79aae0` | held | HELD | 2.7 |
| [11000812](11000812/README.md) | Hotel Greenfield | Greenfield | `c1c2e5c0-d41c-4670-88b4-3a37bb79aae0` | held | HELD | 3.3 |
| [79000880](79000880/README.md) | Warren Opera House Block and Hetherington Block | Greenfield | `c1c2e5c0-d41c-4670-88b4-3a37bb79aae0` | held | HELD | 3.0 |
| [80001428](80001428/README.md) | Chicago, Rock Island and Pacific Railroad: Stuart Passenger Station | Stuart | `c4def7bb-9394-46be-9f3c-08cdc658ceb8` | held | HELD | 3.3 |
| [81000224](81000224/README.md) | Adair County Courthouse | Greenfield | `c1d1a6a7-7cf9-427f-9675-c9037f038302` | held | HELD | 3.0 |
| [95001314](95001314/README.md) | Loucks Grove Church | Greenfield | `5d9c5430-b89b-4065-9f35-d14b11a76992` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

- 14000623 Greenfield Public Square Historic District — status unmatched, held: district: census only, contributing buildings not individually matched this run
- 74000776 Catalpa — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 98000775 Adair Viaduct — status unmatched, held: structure: tier S, never forced into a building footprint
