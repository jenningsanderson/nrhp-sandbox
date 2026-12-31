# Craig County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-craig-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 9 · sculpt scripts: 7 · census refs without sculpt: 2
- Index counts: `{"entries": 9, "finished": 1, "held": 6, "queued": 0, "unmatched": 2, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [04000521](04000521/README.md) | McDougal Filling Station | Vinita | `b99e49ff-db67-4e96-8b74-df5b410e2829` | held | HELD | 3.3 |
| [11000894](11000894/README.md) | Carselowey House | Vinita | `7948d382-fa41-4dbf-99dd-e0eae424fb0f` | held | HELD | 3.3 |
| [84002994](84002994/README.md) | Craig County Courthouse | Vinita | `38a9e6cb-d5e2-4035-8d0b-bf20a6966348` | finished | PASS | 3.5 |
| [94001608](94001608/README.md) | Hotel Vinita | Vinita | `10260b20-7aef-4b84-989b-60db0a8551e9` | held | HELD | 3.4 |
| [95000029](95000029/README.md) | Randall Tire Company | Vinita | `67c8f9f5-f4d2-4155-9b2f-26bbe3cd19eb` | held | HELD | 2.8 |
| [95000030](95000030/README.md) | Spraker Service Station | Vinita | `0268f109-bf02-4793-9ccf-586f46b9dde2` | held | HELD | 2.9 |
| [99000673](99000673/README.md) | First Methodist-Episcopal Church, South | Vinita | `9a5e0428-08a5-487a-8321-ef473773f86d` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

- 09000072 Little Cabin Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 09000974 Attucks School — status unmatched, held: no defensible footprint: nearest candidate 213.1m score 0.0
