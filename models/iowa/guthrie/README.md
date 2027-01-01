# Guthrie County, Iowa — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `iowa-guthrie-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 8, "finished": 0, "held": 6, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00001478](00001478/README.md) | All Saints Catholic Church | Stuart | `3693c913-a352-40db-a6da-67080d02aa51` | held | HELD | 3.3 |
| [100003261](100003261/README.md) | Yale High School Gymnasium | Yale | `a922ef7c-70d0-4b89-ad03-7fec0f5da046` | held | HELD | 3.3 |
| [13000924](13000924/README.md) | Sexton Hotel | Stuart | `e845638d-d5b8-47bc-b116-a67b52ac60f5` | held | HELD | 2.9 |
| [86001433](86001433/README.md) | Octagon Barn, Richland Township | Jamaica | `655f211a-7ade-4bad-8de8-95584519e0b5` | held | HELD | 3.2 |
| [96000400](96000400/README.md) | Masonic Temple Building | Stuart | `0996536d-9cdb-426d-befa-0aaf75cfe0c2` | held | HELD | 3.2 |
| [98001206](98001206/README.md) | Cretsinger, John, House | Coon Rapids | `0b864e90-37fa-4d77-affc-a8407901ddb8` | held | HELD | 3.1 |

## Census refs without a sculpt script yet

- 09000610 Garst, Roswell and Elizabeth, Farmstead Historic District — status unmatched, held: district: census only, contributing buildings not individually matched this run
- 90001671 Springbrook State Park, Civilian Conservation Corps Area — status unmatched, held: district: census only, contributing buildings not individually matched this run
