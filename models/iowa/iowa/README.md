# Iowa County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-iowa-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 10 · sculpt scripts: 7 · packages built: 7 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 10, "finished": 1, "held": 6, "queued": 0, "unmatched": 3, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [66000336](66000336/README.md) | Upper South Hotel | Middle Amana | `d1fcc9dd-d316-41ba-8cf9-154983c50f32` | held | HELD | 2.9 |
| [81000247](81000247/README.md) | Iowa County Courthouse | Marengo | `680d4635-05c7-4dbd-b231-c324942fcb42` | finished | PASS | 3.7 |
| [82002622](82002622/README.md) | Baird, E. J., House | Millersburg | `443cf43e-f1aa-4a08-8b20-5f458e07d906` | held | HELD | 2.8 |
| [83000370](83000370/README.md) | Lenox Township Church of the New Jersalem | Norway | `c8b5113c-2269-43d0-8bd7-d71f9def9308` | held | HELD | 3.4 |
| [83000371](83000371/README.md) | St. Michael's Church, Cemetery, Rectory and Ancient Order of Hibernians Hall | Parnell | `d0cb82a6-6217-4165-8dce-7d194a67f038` | held | HELD | 3.2 |
| [90001196](90001196/README.md) | Ladora Savings Bank | Ladora | `40f69f4a-91c6-4796-9e82-adbf35bb2bc6` | held | HELD | 3.3 |
| [96000697](96000697/README.md) | Hughes, David and M. Maria, House | Williamsburg | `6e8b4d1f-e597-4880-b6c3-d2d628067d59` | held | HELD | 3.1 |

## Census refs without a sculpt script yet

- 77000519 Pilot Grove — status unmatched, held: site: census only
- 85001381 Turner, Fred G., House — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 86001440 Plagmann Round Barn — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
