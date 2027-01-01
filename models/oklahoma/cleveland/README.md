# Cleveland County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-cleveland-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 28 · sculpt scripts: 17 · census refs without sculpt: 11
- Index counts: `{"entries": 28, "finished": 10, "held": 7, "queued": 0, "unmatched": 11, "publishableRefs": 10}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00001573](00001573/README.md) | United States Post Office--Norman | Norman | `7c9e1109-ac73-46f6-ad1a-4d412d859c6a` | finished | PASS | 3.5 |
| [00001581](00001581/README.md) | Norman Public Library | Norman | `32074a30-c54b-4614-9fb0-1b05c569a6bb` | finished | PASS | 3.6 |
| [01000071](01000071/README.md) | Bizzell Library, University of Oklahoma | Norman | `31ad1331-3b67-4d41-a093-db81a313eeb6` | held | HELD | 3.4 |
| [01000655](01000655/README.md) | Ledbetter, H.E., House | Norman | `df38f476-390f-4df6-ac71-b204fad303dd` | held | HELD | 3.1 |
| [100001864](100001864/README.md) | Park Etude | Norman | `f77fbf08-3806-4638-bed4-af1a71ac5095` | held | HELD | 3.3 |
| [14000049](14000049/README.md) | Logan Apartments | Norman | `d808846a-9d41-4791-a681-b42387488aa5` | finished | PASS | 3.5 |
| [14001026](14001026/README.md) | Union School District 19 1/2 | Newalla | `a3b79100-7c74-428b-a627-1766a92aed5b` | held | HELD | 3.4 |
| [15000866](15000866/README.md) | University of Oklahoma Armory | Norman | `c39960af-1e48-4092-8bd9-e7681a798460` | finished | PASS | 3.5 |
| [76001558](76001558/README.md) | President's House, University of Oklahoma | Norman | `41065759-1922-4576-9b4a-bbf94d435640` | finished | PASS | 3.6 |
| [78002227](78002227/README.md) | Sooner Theater Building | Norman | `c71c1252-ec84-4ed1-9641-19be90cfc1e6` | held | HELD | 3.5 |
| [82003675](82003675/README.md) | Beta Theta Pi Fraternity House, The University of Oklahoma | Norman | `f358a5e6-26de-4d00-a2d6-d46e1cb402b7` | held | HELD | 3.1 |
| [84000379](84000379/README.md) | Moore Public School Building | Moore | `88f0fbd8-87a2-409e-add8-0d9cd77105df` | finished | PASS | 3.6 |
| [85002788](85002788/README.md) | Moore-Lindsay House | Norman | `4a13daa9-6ea6-4f5f-ace2-f9cc1e441488` | finished | PASS | 3.6 |
| [86003466](86003466/README.md) | Jacobson, Oscar B., House | Norman | `ffac21b2-fb40-4bf7-8de4-a860cb43356a` | finished | PASS | 3.5 |
| [90000123](90000123/README.md) | Casa Blanca | Norman | `27c72a18-b735-42fe-95b2-5bd96c09ff15` | held | HELD | 3.4 |
| [90002203](90002203/README.md) | Santa Fe Depot | Norman | `9cb35539-63db-4d2f-8a18-4cfc9b9efb41` | finished | PASS | 3.5 |
| [91001902](91001902/README.md) | Gimeno, Patricio, House | Norman | `69b7d1f4-bd56-42d8-8490-cf3ee5ac55ec` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 00001572 Norman City Park New Deal Resources — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 00001580 Cleveland County Courthouse — status unmatched, held: no defensible footprint: nearest candidate 26.7m score 13.3
- 01001354 Bavinger, Eugene, House — status unmatched, held: no defensible footprint: nearest candidate 238.5m score 0.0
- 100002882 Southridge Addition Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100011139 Prairie House — status unmatched, held: no defensible footprint: nearest candidate 109.6m score 0.0
- 100012474 Spann House — status unmatched, held: no defensible footprint: nearest candidate 164.4m score 30.0
- 11000334 Oklahoma Center for Continuing Education Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 12000111 Downtown Norman Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78002226 Norman Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83002081 Mardock Mission — status unmatched, held: no defensible footprint: nearest candidate 102.1m score 0.0
- 91001904 DeBarr Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
