# Pottawatomie County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-pottawatomie-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 18 · sculpt scripts: 7 · census refs without sculpt: 11
- Index counts: `{"entries": 18, "finished": 3, "held": 4, "queued": 0, "unmatched": 11, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000622](00000622/README.md) | Aldridge Hotel | Shawnee | `c88d61cc-681c-4346-8025-29a139cc5e0e` | finished | PASS | 3.6 |
| [00000624](00000624/README.md) | Barnard Elementary School | Tecumseh | `17491754-3939-4468-94a0-5ee2316b86a0` | held | HELD | 3.0 |
| [74001667](74001667/README.md) | Santa Fe Depot | Shawnee | `2f23da30-0c04-4092-a804-2d68e7c20a94` | held | HELD | 2.8 |
| [75001572](75001572/README.md) | St. Gregory's Abbey and College | Shawnee | `432bdd1f-dd77-4a5d-a5d7-ded0577097bc` | finished | PASS | 3.7 |
| [83002124](83002124/README.md) | Nuckolls House | Shawnee | `58284576-fded-46b3-a4a4-7e6bd164d687` | finished | PASS | 3.6 |
| [83002126](83002126/README.md) | Walker House | Shawnee | `22a8a46e-905f-41f4-8e55-2c3c0af519b3` | held | HELD | 3.1 |
| [84003424](84003424/README.md) | Pottawatomie County Courthouse | Shawnee | `0e0f1bf4-6120-4829-ae93-232c542dc0bf` | held | HELD | 2.7 |

## Census refs without a sculpt script yet

- 00001579 Bell Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 10000070 Old Santa Fe Railroad Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 100005083 State National Bank Building — status unmatched, held: no defensible footprint: nearest candidate 0.0m score 90.0
- 10000625 Squirrel Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 73001569 Shawnee Friends Mission — status unmatched, held: no defensible footprint: nearest candidate 35.1m score 4.9
- 83002121 Beard Cabin — status unmatched, held: no defensible footprint: nearest candidate 21.2m score 18.8
- 83002122 Governors Mansion — status unmatched, held: no defensible footprint: nearest candidate 348.0m score 0.0
- 83002123 Kerfoot House — status unmatched, held: no defensible footprint: nearest candidate 263.7m score 0.0
- 83002125 Sacred Heart Mission Site — status unmatched, held: site: tier S, never forced into a building footprint
- 85002512 Billington Building — status unmatched, held: no defensible footprint: nearest candidate 311.6m score 0.0
- 85002517 Douglas, H. T., Mansion and Garage — status unmatched, held: no defensible footprint: nearest candidate 299.2m score 0.0
