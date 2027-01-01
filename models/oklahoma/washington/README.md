# Washington County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-washington-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 12 · sculpt scripts: 7 · census refs without sculpt: 5
- Index counts: `{"entries": 12, "finished": 2, "held": 5, "queued": 0, "unmatched": 5, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [14000055](14000055/README.md) | Washington County Memorial Hospital | Bartlesville | `62571a01-c2dc-49f9-adcb-60f5c19dee32` | held | HELD | 3.4 |
| [15000330](15000330/README.md) | Comer, C.A., House | Dewey | `3d604460-f95f-4d11-9018-a698fe2f048f` | held | HELD | 2.9 |
| [74001670](74001670/README.md) | Price Tower | Bartlesville | `c2753fba-c434-484c-8dff-9f966f0bd477` | held | PASS | 3.7 |
| [75001576](75001576/README.md) | Phillips, Frank and Jane, House | Bartlesville | `daf535f7-c28f-4c34-bb38-00b0cf627e17` | finished | PASS | 3.5 |
| [75001578](75001578/README.md) | Dewey Hotel | Dewey | `5a34d914-9ecb-464c-bd72-5ce0f3ac3cde` | held | HELD | 3.2 |
| [81000469](81000469/README.md) | Old Washington County Courthouse | Bartlesville | `3ab20a53-af67-45d9-afec-6697f3ff0140` | finished | PASS | 3.5 |
| [82003716](82003716/README.md) | LaQuinta | Bartlesville | `60c60f06-a73e-423c-9c21-c66c6ee46db4` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 09000080 House at 1554 SW Rogers — status unmatched, held: no defensible footprint: nearest candidate 0.0m score 90.0
- 100005865 First United Methodist Church — status unmatched, held: no defensible footprint: nearest candidate 307.1m score 0.0
- 72001077 Nellie Johnstone No. 1 — status unmatched, held: structure: tier S, never forced into a building footprint
- 89002122 Civic Center — status unmatched, held: no defensible footprint: nearest candidate 0.0m score 90.0
- 91001905 Bartlesville Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
