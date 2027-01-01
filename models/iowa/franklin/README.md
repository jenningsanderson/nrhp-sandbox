# Franklin County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-franklin-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 12 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 6
- Index counts: `{"entries": 12, "finished": 1, "held": 5, "queued": 0, "unmatched": 6, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [76000772](76000772/README.md) | Franklin County Courthouse | Hampton | `364fd340-439b-445e-9057-6a091dc8fdcb` | held | HELD | 2.9 |
| [86001431](86001431/README.md) | Wood, Herman, Round Barn | Iowa Falls vicinity | `9b5b33ed-bd27-4676-b756-bf5850bfcdb2` | held | HELD | 2.9 |
| [89002307](89002307/README.md) | Reeve Electric Association Plant | SW of Hampton | `f9b887db-e271-45dd-8f75-a502efeb5447` | held | HELD | 3.4 |
| [91001828](91001828/README.md) | Franklin County G. A. R. Soldiers' Memorial Hall | Hampton | `6170cb81-00ea-4da4-ab69-53b2ed4e8695` | held | HELD | 2.9 |
| [91001829](91001829/README.md) | Boehmler, H. E., House | Hampton | `952f5429-f2c3-470b-b7db-d02dce74c3d2` | held | HELD | 3.3 |
| [96000896](96000896/README.md) | Franklin County Sheriff's Residence and Jail | Hampton | `7b600818-9f43-40ce-99d8-45702a0762c7` | finished | PASS | 3.7 |

## Census refs without a sculpt script yet

- 03000834 Hampton Double Square Historic District — status unmatched, held: district: census only, contributing buildings not individually matched this run
- 15000726 St. John's Danish Evangelical Lutheran Church Historic District — status unmatched, held: district: census only, contributing buildings not individually matched this run
- 79000896 Reeve, Leander, House — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 81000237 Maysville Schoolhouse — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 87000011 Harriman, Dr. O. B., House — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 90001672 Beeds Lake State Park, Civilian Conservation Corps Area — status unmatched, held: district: census only, contributing buildings not individually matched this run
