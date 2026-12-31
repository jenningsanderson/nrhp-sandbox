# Belknap County, New Hampshire — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-hampshire-belknap-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 45 · sculpt scripts: 33 · census refs without sculpt: 12
- Index counts: `{"entries": 45, "finished": 26, "held": 7, "queued": 0, "unmatched": 12, "publishableRefs": 26}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000198](00000198/README.md) | District No. 9 Schoolhouse | Gilford | `5ea496b2-f856-4ef8-bdbb-fc3de1254c78` | finished | PASS | 3.6 |
| [07000552](07000552/README.md) | Rowe, Benjamin, House | Gilford | `e5de2083-c85d-4128-b71f-a25cb971824f` | finished | PASS | 3.8 |
| [100005742](100005742/README.md) | Colonial Theatre Complex | Laconia | `591b304f-899b-48bc-a9a8-bdf3303a3d42` | held | HELD | 3.0 |
| [100008793](100008793/README.md) | Gilman, Dudley, Homestead | Belmont | `6e618755-29ee-4e47-9f3c-bdc4d0b64c6a` | held | HELD | 2.8 |
| [11000766](11000766/README.md) | Federal Building | Laconia | `f2c6bd53-20ed-4bce-a1bc-3893a9db9615` | finished | PASS | 4.0 |
| [71000046](71000046/README.md) | Belknap--Sulloway Mill | Laconia | `4807b6f0-3c93-4d42-b30e-af1a2ba8f0c5` | finished | PASS | 4.2 |
| [71000047](71000047/README.md) | Busiel--Seeburg Mill | Laconia | `f84992c0-d15d-4aae-b2a7-58eb982872f3` | finished | PASS | 3.8 |
| [78000209](78000209/README.md) | First Freewill Baptist Church | East Alton | `66e90a39-da72-49c4-bda1-4031734f3d3c` | held | HELD | 3.6 |
| [80000265](80000265/README.md) | House by the Side of the Road | Tilton | `781f8490-01c0-4906-9f48-e9ddede99621` | finished | PASS | 3.6 |
| [80000266](80000266/README.md) | Morrill, John J., Store | Gilford | `fbee62cf-84af-4262-ad09-6a75bd0493a1` | held | HELD | 3.4 |
| [82001666](82001666/README.md) | Kimball Castle | Gilford | `53cd1295-edc4-4eec-99da-33385907da36` | finished | PASS | 3.6 |
| [82001667](82001667/README.md) | Laconia Passenger Station | Laconia | `6ce83cc0-e197-4e96-be16-acfe084c8ca1` | held | HELD | 3.4 |
| [82004990](82004990/README.md) | Laconia District Court | Laconia | `5ddd8e33-8072-4d9e-92b8-ab00df8d1b0a` | finished | PASS | 3.6 |
| [83001124](83001124/README.md) | Alton Bay Railroad Station | Alton | `1e0da692-ef46-4b1f-9c14-d639513ae7be` | finished | PASS | 3.6 |
| [83001125](83001125/README.md) | Centre Congregational Church | Gilmanton | `c7d8f96e-0016-4504-a36b-d9001f7b0fe6` | finished | PASS | 3.6 |
| [83001127](83001127/README.md) | Gilmanton Academy | Gilmanton | `87458a7c-941c-447b-99ce-17c76f959276` | finished | PASS | 4.0 |
| [84000514](84000514/README.md) | Meredith Public Library | Meredith | `5b043ae6-a465-4f36-bca4-f27333836745` | finished | PASS | 3.6 |
| [84000516](84000516/README.md) | Dana Meeting House | New Hampton | `712a06cf-3700-41e2-be23-32c5f707c6f2` | finished | PASS | 4.0 |
| [84002508](84002508/README.md) | Bay Meeting House and Vestry | Sanbornton | `425da11a-4024-43e2-bc54-06d2d3d8c8c5` | finished | PASS | 3.8 |
| [85000474](85000474/README.md) | New Hampton Community Church | New Hampton | `2cba1159-19fe-48b3-9cb0-799e4c8dc763` | finished | PASS | 3.8 |
| [85001198](85001198/README.md) | United Baptist Church of Lakeport | Laconia | `fb0dda83-920f-41d0-9c0a-276f9f5671d7` | finished | PASS | 4.0 |
| [85002185](85002185/README.md) | Gale Memorial Library | Laconia | `2c1407a4-62dc-4418-8287-2a18d68fc9df` | finished | PASS | 3.6 |
| [85002191](85002191/README.md) | Belmont Public Library | Belmont | `47c34cb2-e28d-44e2-b5b1-d189f6d0eed1` | finished | PASS | 3.8 |
| [85002779](85002779/README.md) | Foss, Oscar, Memorial Library | Barnstead | `b20fbb0e-2722-44d2-a00f-1470f3bde8a6` | held | HELD | 3.2 |
| [86002165](86002165/README.md) | Goss, Ossian Wilbur, Reading Room | Laconia | `53a39548-afd5-414f-ad42-35a488e25455` | finished | PASS | 3.6 |
| [88001437](88001437/README.md) | Gordon--Nash Library | New Hampton | `0f34fd01-ce6c-490a-9fc0-762a662ec8f4` | finished | PASS | 3.6 |
| [89002059](89002059/README.md) | First Baptist Church of Gilmanton | Gilmanton | `2f17c0ea-6554-434a-9504-7f1c02eb1107` | finished | PASS | 3.8 |
| [90000386](90000386/README.md) | First Congregational Church | Alton | `aa93f671-75c7-4e40-a5cb-93781369a4ee` | finished | PASS | 4.0 |
| [90000387](90000387/README.md) | Second Free Baptist Church | Alton | `5b6e21ff-d3e0-4bbc-9e42-f7f3e8d3329c` | finished | PASS | 4.0 |
| [94001094](94001094/README.md) | Busiel, John W., House | Laconia | `2c1407a4-62dc-4418-8287-2a18d68fc9df` | held | HELD | 3.4 |
| [97001102](97001102/README.md) | Mooney, Washington, House | New Hampton | `32346633-54cf-461a-a647-dab4301d4a52` | finished | PASS | 3.8 |
| [98000196](98000196/README.md) | Smith Meeting House | Gilmanton | `407a0915-47c7-44ca-afbf-f30154dcc87e` | finished | PASS | 4.0 |
| [98000198](98000198/README.md) | New Hampton Town House | New Hampton | `09e4124c-b830-440c-9328-4d8a6c2e8e7f` | finished | PASS | 3.8 |

## Census refs without a sculpt script yet

- 80000264 Endicott Rock — status unmatched, held: site: tier S, never forced into a building footprint
- 80000267 New Hampshire Veterans' Association Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80000268 Tilton Island Park Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 80000417 Sanbornton Square Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82004995 Tilton, Charles E., Mansion — status unmatched, held: tier B (tranche-notes belknap-1): no defensible footprint; nearest candidates 32.8m score 7.2 / 123.4m named Tilton House of Pizza, no size/address convergence for mansion
- 83001126 Centre Harbor Village Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83001128 Tilton Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84002512 Monument Square Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85002189 Evangelical Baptist Church — status unmatched, held: tier B (tranche-notes belknap-2): point-in-footprint candidate is Laconia Passenger Station (82001667), wrong identity; no other defensible church footprint near Veterans Sq
- 86002252 US Post Office--Laconia Main — status unmatched, held: tier B (tranche-notes belknap-2): NRHP point ~480m off; nearest candidates 16.1m score 23.9 (54.9m2, too small) / 246.7m Congregational Church, no defensible post-office footprint
- 86003368 First Free Will Baptist Church in Meredith — status unmatched, held: tier C (tranche-notes belknap-2): no candidate within 169.9m, all score 0; church footprint absent/not identifiable on Winona Rd
- 89000188 Gilmanton Iron Works Library — status unmatched, held: no defensible footprint: nearest candidate ~203m (tranche-notes belknap-3; match file 209.5m score 0), no convergence
