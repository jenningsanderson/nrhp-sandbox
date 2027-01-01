# Ottawa County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-ottawa-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 20 · sculpt scripts: 14 · census refs without sculpt: 6
- Index counts: `{"entries": 20, "finished": 5, "held": 9, "queued": 0, "unmatched": 6, "publishableRefs": 5}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03000097](03000097/README.md) | Tri-State Zinc and Lead Ore Producers Association Office | Picher | `13b02cdb-d541-4a3a-853a-6b40cbc6fc06` | finished | PASS | 3.6 |
| [03001240](03001240/README.md) | Narcissa D-X Gas Station | Miami | `cd732518-f62e-4352-9619-228bf4e95440` | held | HELD | 3.3 |
| [04000122](04000122/README.md) | Ottawa County Courthouse | Miami | `e7a80f27-3f39-4cf7-81d9-aff7e736b2e0` | held | HELD | 3.4 |
| [04000524](04000524/README.md) | Riviera Courts--Motel | Miami | `6bf9aaf0-5545-4fec-a792-2d311034e540` | held | HELD | 3.2 |
| [100000769](100000769/README.md) | Walker, Isaiah, House | Wyandotte | `1c54d251-eade-427d-8b18-381cf66ddf67` | held | HELD | 3.4 |
| [100012147](100012147/README.md) | Hudson Service Station | Miami | `d0cc1b64-0024-4fda-a2ee-555ab1a7bda4` | held | HELD | 3.0 |
| [11000340](11000340/README.md) | Dobson Family House | Miami | `e32c4fac-55e6-449b-8bb4-5245afaa5adb` | held | HELD | 3.2 |
| [83002113](83002113/README.md) | Coleman, George L., Sr., House | Miami | `af957a1b-4227-47db-b183-76af3ad091c1` | finished | PASS | 3.5 |
| [83002114](83002114/README.md) | Coleman Theatre | Miami | `78ad028c-ffc2-46a7-9c8a-1413dfc27072` | finished | PASS | 3.6 |
| [83002115](83002115/README.md) | Commerce Building/Hancock Building | Miami | `504adba3-4f16-43ce-a433-accb951e4c65` | held | HELD | 3.1 |
| [83002116](83002116/README.md) | Peoria Indian School | Miami | `6832f547-7f51-43ae-bf2c-95ec7387c29c` | finished | PASS | 3.5 |
| [91001903](91001903/README.md) | McNaughton, John Patrick, Barn | Quapaw | `c73f4caf-f138-4940-9d9b-50d1c59fdc78` | held | HELD | 3.1 |
| [95000039](95000039/README.md) | Cities Service Station | Afton | `4914eed0-5110-48d3-b0e9-7127d2eb0ade` | finished | PASS | 3.6 |
| [95000041](95000041/README.md) | Miami Marathon Oil Company Service Station | Miami | `c1152f3a-2668-409d-aa24-1cc1d817486e` | held | HELD | 3.5 |

## Census refs without a sculpt script yet

- 09000357 Miami Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100007856 Nine Tribes Tower — status unmatched, held: no defensible footprint: nearest candidate 316.7m score 0.0
- 80003293 Modoc Mission Church and Cemetery — status unmatched, held: no defensible footprint: nearest candidate 225.1m score 0.0
- 83002117 Peoria Tribal Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 94001610 Miami Original Nine-Foot Section of Route 66 Roadbed — status unmatched, held: structure: tier S, never forced into a building footprint
- 95000040 Horse Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
