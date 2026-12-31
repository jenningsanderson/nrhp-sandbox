# Coahoma County, Mississippi — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `mississippi-coahoma-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 12 · sculpt scripts: 8 · census refs without sculpt: 4
- Index counts: `{"entries": 12, "finished": 3, "held": 5, "queued": 0, "unmatched": 4, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02000854](02000854/README.md) | WROX Building | Clarksdale | `6c450310-56bd-4b71-bb52-f56abff15f43` | finished | PASS | 3.6 |
| [03000589](03000589/README.md) | Clark, John, House | Clarksdale | `517f7e70-82c2-4ffc-b99f-6c0237c3c56f` | finished | PASS | 3.8 |
| [08000196](08000196/README.md) | Bobo Senior High School Building | Clarksdale | `b5aa0871-8efe-4bb4-9f27-bf928c4bef89` | held | HELD | 3.2 |
| [09000110](09000110/README.md) | Woolworth Building | Clarksdale | `854362b7-6f11-4369-9996-9472d6472e5d` | held | HELD | 3.0 |
| [100002027](100002027/README.md) | Myrtle Hall Branch Library for Negroes | Clarksdale | `eac0c2fd-4f34-4cef-85bc-03df9c206913` | held | HELD | 3.0 |
| [94000646](94000646/README.md) | Alcazar Hotel, New | Clarksdale | `cd56912c-01ad-408f-a2ed-acebc8f5fc5e` | finished | PASS | 3.6 |
| [94001305](94001305/README.md) | Prairie Plantation House | Clarksdale | `d0c0ca29-2611-4f13-9699-bedc4d415241` | held | HELD | 3.0 |
| [95001194](95001194/README.md) | Yazoo and Mississippi Valley Passenger Depot | Clarksdale | `2f2f15b6-1358-4b56-89d0-4d28aaaabe9c` | held | HELD | 3.0 |

## Census refs without a sculpt script yet

- 09000763 Clarksdale Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100012729 Coahoma Community College — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 73001006 Yazoo Pass Levee — status unmatched, held: site: tier S, never forced into a building footprint
- 98001608 Friars Point Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
