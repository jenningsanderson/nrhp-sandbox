# Dickinson County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-dickinson-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 12 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 10
- Index counts: `{"entries": 12, "finished": 0, "held": 2, "queued": 0, "unmatched": 10, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [07000452](07000452/README.md) | Antlers Hotel | Spirit Lake | `4d870d0a-5955-46fc-b36d-eaa11940a3b8` | held | HELD | 3.1 |
| [80001448](80001448/README.md) | Spirit Lake Public Library | Spirit Lake | `9d732177-9d3b-4d43-9d47-28f3dcf33c98` | held | HELD | 2.8 |

## Census refs without a sculpt script yet

- 10000021 Mini-Wakan State Park Historic District — status unmatched, held: district: census only, contributing buildings not individually matched this run
- 73000724 Spirit Lake Massacre Log Cabin — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 77000510 Clark, Gerome, House — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 90001661 Gull Point State Park, Area A — status unmatched, held: district: census only, contributing buildings not individually matched this run
- 90001662 Gull Point State Park, Area B — status unmatched, held: district: census only, contributing buildings not individually matched this run
- 90001674 Pillsbury Point State Park — status unmatched, held: structure: tier S, never forced into a building footprint
- 90001675 Pikes Point State Park Shelter and Steps — status unmatched, held: district: census only, contributing buildings not individually matched this run
- 90001676 Trappers Bay State Park Picnic Shelter — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 91001830 Iowa Lakeside Laboratory Historic District — status unmatched, held: district: census only, contributing buildings not individually matched this run
- 98000789 Okoboji Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
