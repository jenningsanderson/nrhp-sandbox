# Hughes County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-hughes-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 10 · sculpt scripts: 8 · census refs without sculpt: 2
- Index counts: `{"entries": 10, "finished": 2, "held": 6, "queued": 0, "unmatched": 2, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [81000463](81000463/README.md) | Holdenville City Hall | Holdenville | `332e7a3c-d101-4a88-b85c-839195540101` | held | HELD | 3.1 |
| [82001496](82001496/README.md) | Stuart Hotel | Stuart | `8e7abed7-f6e3-4977-ad84-44666fb96478` | finished | PASS | 3.5 |
| [83002090](83002090/README.md) | Turner, John E., House | Holdenville | `2f2e6e43-1a6e-4bdb-8263-a39d4dd1ddb4` | held | HELD | 3.4 |
| [88001385](88001385/README.md) | Dustin Agricultural Building | Dustin | `90e7915a-a9d2-46e2-b632-82c9e7a0b4e8` | held | HELD | 2.8 |
| [88001386](88001386/README.md) | Holdenville Armory | Holdenville | `0264c1b8-6883-46c6-970c-91522ada22d8` | held | HELD | 3.3 |
| [88001388](88001388/README.md) | Moss School Gymnasium | Holdenville | `69420b32-3116-4391-a803-d6a02395aad7` | held | HELD | 2.8 |
| [88001390](88001390/README.md) | Wetumka Armory | Wetumka | `aa2a84f5-1171-40d6-9044-c62c38718002` | finished | PASS | 3.5 |
| [88001391](88001391/README.md) | Wetumka Cemetery Pavilion and Fence | Wetumka | `da63f0ce-844b-4c31-8100-2fe459c64f1f` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 74001662 Levering Mission — status unmatched, held: no defensible footprint: nearest candidate 264.7m score 0.0
- 88001389 Spaulding School Gymnasium--Auditorium — status unmatched, held: no defensible footprint: nearest candidate 35.6m score 4.4
