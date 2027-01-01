# Mitchell County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-mitchell-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 12 · sculpt scripts: 8 · packages built: 8 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 12, "finished": 0, "held": 8, "queued": 0, "unmatched": 4, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00001678](00001678/README.md) | Deering, Nathaniel Cobb and Lucetia Baily, House | Osage | `287852ca-94f5-43f6-a0cc-80b3799a3f9f` | held | HELD | 2.8 |
| [100004976](100004976/README.md) | Saint Ansgar Public School | St. Ansgar | `ae6cbc1f-d7b4-4df3-9af3-a1be39de9e7c` | held | HELD | 3.4 |
| [100007944](100007944/README.md) | Our Savior's Lutheran Church | Osage | `ce8b946a-71f6-415f-9c24-aff8ba352952` | held | HELD | 2.9 |
| [76000795](76000795/README.md) | First Lutheran Church | St. Ansgar | `c4c40b86-560c-415f-a33f-8c248653f3b8` | held | HELD | 3.9 |
| [77000540](77000540/README.md) | Severson, Nels, Barn | Carpenter | `78ef24d2-ad12-45aa-aa66-caa104171d9d` | held | HELD | 3.6 |
| [77000541](77000541/README.md) | Cedar Valley Seminary | Osage | `1d7246b0-4db6-4924-8085-56aeafe2cd89` | held | HELD | 3.4 |
| [77000542](77000542/README.md) | Mitchell County Courthouse | Osage | `4030ff90-4d1b-4b57-ae30-4e627acd1a43` | held | HELD | 3.0 |
| [77000543](77000543/README.md) | Union Presbyterian Church | Stacyville | `9002d59d-fc7d-4399-a2cb-388a1793c62e` | held | HELD | 3.5 |

## Census refs without a sculpt script yet

- 02001028 Walnut Grove School — status unmatched, held: building: no defensible footprint match at/above threshold in Overture 2026-12-16.0 (tier by candidate score in metadata)
- 02001030 Osage Commercial Historic District — status unmatched, held: district: census only, contributing buildings not individually matched this run
- 78001246 Mitchell Powerhouse and Dam — status unmatched, held: structure: tier S, never forced into a building footprint
- 98000495 Otranto Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
