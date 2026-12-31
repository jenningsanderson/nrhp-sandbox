# Anchorage County, Alaska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `alaska-anchorage-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 32 · sculpt scripts: 24 · packages built: 24 · package failures: 0 · census refs without sculpt: 8
- Index counts: `{"entries": 32, "finished": 11, "held": 13, "queued": 0, "unmatched": 8, "publishableRefs": 11}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000022](01000022/README.md) | Gill, Oscar, House | Anchorage | `30ff4c4a-8b28-4db9-a11b-f8c5d1b3f022` | finished | PASS | 3.8 |
| [01000938](01000938/README.md) | Spring Creek Lodge | Chugiak | `9ca2c640-5f6a-4170-a110-cadec99c2f8e` | held | HELD | 3.2 |
| [02000562](02000562/README.md) | Mt. Alyeska Roundhouse | Girdwood | `d7e8113f-99f3-4ee9-9967-a67339fb2650` | held | HELD | 2.9 |
| [04000717](04000717/README.md) | Civil Works Residential Dwellings | Anchorage | `5973f6e6-e656-4f1e-8494-ceae6f418a90` | finished | PASS | 3.5 |
| [08000882](08000882/README.md) | McKinley Tower Apartments | Anchorage | `20db38ca-63a6-474f-afa0-5f9ba1396885` | held | HELD | 3.0 |
| [100003109](100003109/README.md) | Greater Friendship Baptist Church | Anchorage | `0e6d59fb-f80c-4b70-a764-3d897d742a62` | held | HELD | 3.3 |
| [100003385](100003385/README.md) | Kulis Hangar 1, Building 3 | Anchorage | `400a7c2d-04b0-49d6-9b42-e7d00480ed4b` | held | HELD | 3.2 |
| [72000189](72000189/README.md) | Old St. Nicholas Russian Orthodox Church | Eklutna | `e592c2cb-67d7-4f9c-9379-feeb43ad8564` | finished | PASS | 3.9 |
| [78000514](78000514/README.md) | Anderson, Oscar, House | Anchorage | `056294f4-1748-46fa-b1f2-c927fb530154` | finished | PASS | 3.7 |
| [78000516](78000516/README.md) | Federal Building-U.S. Courthouse | Anchorage | `d9387ed2-87da-4131-a02b-7c0303fa62c7` | finished | PASS | 3.6 |
| [79000409](79000409/README.md) | Campus Center | Anchorage | `1583461a-8308-4e9f-80fa-6e827dd6aedd` | finished | PASS | 3.5 |
| [80000745](80000745/README.md) | Anchorage City Hall | Anchorage | `4827450c-948e-43e8-8b1b-b9057a2f53b8` | held | HELD | 3.4 |
| [80000747](80000747/README.md) | Pioneer School House | Anchorage | `30e9fc44-fbbd-4a29-af13-524206b8fbe0` | finished | PASS | 3.6 |
| [82001620](82001620/README.md) | Fourth Avenue Theatre (AHRS Site No. ANC-284) | Anchorage | `b5bf6c3d-5195-4e3a-98e3-f67a10fa52f8` | held | HELD | 3.0 |
| [85003113](85003113/README.md) | Potter Section House | Anchorage | `2528e3fe-7e3f-4d67-aed0-47c6d46fb282` | finished | PASS | 3.6 |
| [86001900](86001900/README.md) | David, Leopold, House | Anchorage | `b5fd9d09-0ae3-4fec-a88d-a35d76de6a38` | held | HELD | 3.4 |
| [86001901](86001901/README.md) | Kimball's Store | Anchorage | `f39f3285-53a3-4a5d-b388-842095d29a27` | held | HELD | 3.4 |
| [88000380](88000380/README.md) | KENI Radio Building | Anchorage | `0770179c-89d5-4e63-813d-08b1d02fe6a4` | finished | PASS | 3.5 |
| [88000730](88000730/README.md) | Wendler Building | Anchorage | `f7c73557-c799-4dfb-b6c6-6e42f260c9a4` | held | HELD | 2.6 |
| [90000825](90000825/README.md) | A. E. C. Cottage No. 23 | Anchorage | `42eb4463-2e60-41bf-b57c-a14ec1354022` | held | HELD | 3.6 |
| [96000094](96000094/README.md) | Alaska Engineering Commission Cottage No. 25 | Anchorage | `ee77824e-fa72-42a0-8c59-59567bae3439` | held | HELD | 3.3 |
| [98000567](98000567/README.md) | Loussac--Sogn Building | Anchorage | `299d2008-b964-45d3-bc49-8659fc0c8c2b` | held | HELD | 3.4 |
| [99000443](99000443/README.md) | Anchorage Hotel Annex | Anchorage | `a14c79b4-2777-424c-913a-a36ae4de1232` | finished | PASS | 3.5 |
| [99001027](99001027/README.md) | Anchorage Depot | Anchorage | `a81cc7c7-b3eb-48b8-922a-48e558248a5b` | finished | PASS | 3.7 |

## Census refs without a sculpt script yet

- 100003171 Block 13 Army Housing Association Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 12000056 Fort Richardson National Cemetery — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 14001147 Government Hill Federal Housing Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78000517 Crow Creek Consolidated Gold Mining Company — status unmatched, held: Crow Creek Mine 15-building complex; nearest pool footprint 268m unnamed, no defensible single footprint, tier C
- 80000746 Eklutna Power Plant — status unmatched, held: Eklutna Power Plant complex (61x27ft power house plus dams/tunnel); nearest footprint 516m, tier C
- 82002071 Alex, Mike, Cabin — status unmatched, held: Mike Alex Cabin 17x20ft + 17x17ft log sections across from Eklutna churches; small pool footprints 86-200m away none defensibly identifiable, tier C
- 93000320 Anchorage Cemetery — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 96000691 Site Summit — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
