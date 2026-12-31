# Jackson County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-jackson-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 12 · sculpt scripts: 5 · census refs without sculpt: 7
- Index counts: `{"entries": 12, "finished": 2, "held": 3, "queued": 0, "unmatched": 7, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [05001417](05001417/README.md) | Baker, W. C., House | Altus | `8790293d-a464-4728-8a1a-0e49b93875a5` | held | HELD | 3.0 |
| [06000116](06000116/README.md) | Olustee Public Library and Park | Olustee | `8b5147e6-134d-4dbf-813c-2cb8ea97aed7` | finished | PASS | 3.5 |
| [08000851](08000851/README.md) | Wichita Falls & Northwestern Railroad Passenger Depot | Altus | `c63e185a-6214-4f73-9a50-dfcd86003d54` | held | HELD | 3.3 |
| [11000337](11000337/README.md) | Garnett, Elmer and Lela, House | Altus | `6482d253-07b1-471a-9160-7730da4cfb8c` | held | HELD | 2.9 |
| [84003064](84003064/README.md) | Jackson County Courthouse | Altus | `6ff1ce7e-7359-4ac6-ba4c-3534dbfe7a6f` | finished | PASS | 3.5 |

## Census refs without a sculpt script yet

- 06000119 Cross S Ranch Headquarters — status unmatched, held: no candidate footprint within 300m of NRHP point
- 07000260 Perryman Ranch Headquarters — status unmatched, held: no defensible footprint: nearest candidate 7.9m score 32.1
- 08000901 Jackson County Courthouse and Jail (Boundary Increase) — status unmatched, held: no defensible footprint: nearest candidate 0.0m score 90.0
- 100002543 Downtown Altus Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100010049 Altus Junior College Library — status unmatched, held: no defensible footprint: nearest candidate 0.0m score 90.0
- 11000336 Frazer Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 76001562 Fullerton Dam — status unmatched, held: structure: tier S, never forced into a building footprint
