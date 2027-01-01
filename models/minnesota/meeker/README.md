# Meeker County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-meeker-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 10 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 10, "finished": 3, "held": 3, "queued": 0, "unmatched": 4, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [75000995](75000995/README.md) | Grand Army of the Republic Hall | Litchfield | `b05d3e1d-143e-42af-a566-0a7c7c92db95` | held | HELD | 3.2 |
| [75000996](75000996/README.md) | Trinity Episcopal Church | Litchfield | `d3b4696d-ebdb-44b0-aa2b-9247b226817a` | held | HELD | 3.4 |
| [84000019](84000019/README.md) | Litchfield Opera House | Litchfield | `dbf58be6-6a14-4391-a334-681c303d5fab` | finished | PASS | 3.6 |
| [84001623](84001623/README.md) | Ames, Henry, House | Litchfield | `6a957794-0aed-4722-b490-1d1cede3ecc7` | finished | PASS | 3.8 |
| [96000191](96000191/README.md) | Universal Laboratories Building | Dassel | `29bb3174-e428-43c1-8ade-a6b04bc1b828` | held | HELD | 2.6 |
| [96001612](96001612/README.md) | District No. 48 School | Dassel | `af21b85d-ee2f-4e69-9071-7484780e06be` | finished | PASS | 4.0 |

## Census refs without a sculpt script yet

- 100011871 Ness Lutheran Church and Cemetery — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78001551 Brightwood Beach Cottage — status unmatched, held: nearest candidate 110.4m score0; no defensible footprint
- 96000192 Litchfield Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 96001560 Bridge No. 90980 — status unmatched, held: structure: tier S, never forced into a building footprint
