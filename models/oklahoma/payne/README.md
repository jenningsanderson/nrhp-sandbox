# Payne County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-payne-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 33 · sculpt scripts: 27 · census refs without sculpt: 6
- Index counts: `{"entries": 33, "finished": 3, "held": 24, "queued": 0, "unmatched": 6, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03000514](03000514/README.md) | Cushing American Legion Building | Cushing | `7c80b8d4-5010-4c56-8fa5-c6e3c8f6988e` | held | HELD | 3.4 |
| [04000519](04000519/README.md) | Oklahoma A & M College Agronomy Barn and Seed House | Stillwater | `152e1785-d7c5-4007-b4da-4cd2b7719cd5` | held | HELD | 3.0 |
| [04001336](04001336/README.md) | Campus Fire Station | Stillwater | `e6580ac3-85e2-4562-8245-f08773dbcfcc` | finished | PASS | 3.6 |
| [07001262](07001262/README.md) | Berry, Luke D., House | Cushing | `758eddf3-a3d6-442b-b84a-0332f12a325d` | held | HELD | 3.2 |
| [09000078](09000078/README.md) | Reifsnyder, Josephine, Lustron House | Stillwater | `0840e9c0-85bb-41a2-99b4-18fc3b64d18b` | held | HELD | 3.3 |
| [09000079](09000079/README.md) | Usher, Christian K., Lustron House | Cushing | `edde08ff-45f0-4424-a514-d2407d63a742` | held | HELD | 3.3 |
| [09000979](09000979/README.md) | Bassett House, The | Cushing | `63cb7138-3695-463e-a267-9e253762354a` | held | HELD | 2.8 |
| [10000619](10000619/README.md) | White Cloud Lodge | Perkins | `0f836b43-30da-417e-b43f-78631baf26c7` | held | HELD | 2.8 |
| [100006630](100006630/README.md) | Lytton Building-Masonic Hall | Stillwater | `29732e82-1d24-4326-9299-eaa0d94da0dd` | held | HELD | 3.0 |
| [100012779](100012779/README.md) | Hotel Cushing | Cushing | `506de267-b4df-4042-9b48-038dc71c3074` | held | HELD | 3.0 |
| [12001039](12001039/README.md) | Gillespie Drilling Company Building | Cushing | `cd232e05-9173-42d9-859b-a5a9b5bc375c` | held | HELD | 3.4 |
| [14000298](14000298/README.md) | Cross, Hamilton, House | Stillwater | `b38552ea-3741-4600-bc91-8eb79f8857cc` | held | HELD | 3.4 |
| [14001030](14001030/README.md) | Oklahoma A&M College Dairy Barn | Stillwater | `b5857d7a-df65-4285-9232-a511bec91a78` | finished | PASS | 3.6 |
| [16000622](16000622/README.md) | Pruett House | Stillwater | `b2fddfbe-1989-45af-8e7b-350f00379c09` | held | HELD | 2.6 |
| [71000672](71000672/README.md) | Old Central, Oklahoma State University | Stillwater | `c38904a5-9f4a-42fd-97bb-1ede104e0d18` | held | HELD | 3.1 |
| [80003294](80003294/README.md) | Berry, James E., House | Stillwater | `0611b338-a939-4d68-95f1-3ff4232c6546` | held | HELD | 3.3 |
| [80004291](80004291/README.md) | Cottonwood Community Center | Stillwater | `d1387974-afbd-4ba4-b70e-0ee4524fb531` | held | HELD | 3.4 |
| [80004292](80004292/README.md) | Frick, William, House | Stillwater | `d036f622-9e13-4ea0-b9be-d315b89e7a33` | held | HELD | 3.3 |
| [80004293](80004293/README.md) | Stillwater Santa Fe Depot | Stillwater | `b8e0f1ad-3b75-44c2-a379-eda249cc5bc6` | held | HELD | 3.3 |
| [81000467](81000467/README.md) | Citizens Bank Building | Stillwater | `fe38b873-ccc7-47e0-bc2c-d4c026818abb` | held | HELD | 3.2 |
| [83002118](83002118/README.md) | Hoke Building | Stillwater | `f5f81ad8-d430-4ab6-beef-3f22342cdb03` | held | HELD | 3.2 |
| [83002119](83002119/README.md) | Selph Building | Stillwater | `b1477feb-0c71-4997-a55e-c76a6b651b6b` | held | HELD | 3.2 |
| [83002120](83002120/README.md) | Walker Building | Stillwater | `62ba74e5-7dd6-4ba9-8d9a-0139b4ae0e1e` | held | HELD | 3.1 |
| [84003410](84003410/README.md) | Payne County Courthouse | Stillwater | `c8238d90-6fa5-483a-82ec-3d99847ec9aa` | held | HELD | 2.7 |
| [86002173](86002173/README.md) | Murphy House | Stillwater | `35e0b88b-2f43-475f-b241-cc09bacaa7b9` | held | HELD | 3.2 |
| [90002182](90002182/README.md) | Pleasant Valley School | Stillwater | `e7344844-2ff0-46e1-bdce-7079e99d6a6c` | finished | PASS | 3.5 |
| [94000480](94000480/README.md) | Cushing Armory | Cushing | `d2d36149-8bf3-4723-889d-bfb7ac42a5ae` | held | HELD | 3.3 |

## Census refs without a sculpt script yet

- 00001578 Perkins Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 14000596 Long Branch Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 71000673 Thorpe, Jim, House — status unmatched, held: no candidate footprint within 300m of NRHP point
- 78002257 Irvings Castle — status unmatched, held: site: tier S, never forced into a building footprint
- 79002017 Hopkins Sandstone House and Farmstead — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79002018 Magruder Plots — status unmatched, held: site: tier S, never forced into a building footprint
