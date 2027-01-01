# Taylor County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-taylor-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 7, "finished": 3, "held": 2, "queued": 0, "unmatched": 2, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02001538](02001538/README.md) | Lenox Hotel | Lenox | `f5a88845-4d1e-4e00-9b7b-364b7753b388` | held | HELD | 3.2 |
| [77000560](77000560/README.md) | Bedford House | Bedford | `a29f8ce7-4dbb-4337-8dd8-12241f4bae8a` | held | HELD | 3.3 |
| [81000271](81000271/README.md) | Taylor County Courthouse | Bedford | `af2d9efb-8e1b-419d-a757-30868f6b01f0` | finished | PASS | 3.5 |
| [99000490](99000490/README.md) | Lenox Round Barn | Bedford | `5e0cdbc3-5bfd-46b2-84aa-9cd6a4913f40` | finished | PASS | 4.2 |
| [99000831](99000831/README.md) | Bedford Oil Company Station | Bedford | `fc51aa1b-0175-4b1a-b5f2-022b3b01557f` | finished | PASS | 3.5 |

## Census refs without a sculpt script yet

- 02001032 Bedford Commercial Historic District — status unmatched, held: district: census only, contributing buildings not individually matched this run
- 83000405 Bedford Public Library — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
