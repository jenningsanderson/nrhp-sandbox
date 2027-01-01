# Las Animas County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-las-animas-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 26 · sculpt scripts: 18 · census refs without sculpt: 8
- Index counts: `{"entries": 26, "finished": 1, "held": 17, "queued": 0, "unmatched": 8, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000005](00000005/README.md) | First Baptist Church | Trinidad | `c3a28077-2fbe-4afa-856b-ea6817e61d6a` | held | HELD | 2.8 |
| [05000783](05000783/README.md) | First Methodist Episcopal Church | Trinidad | `4ab9a542-5f6a-4437-9932-169f39ae9e06` | held | HELD | 3.3 |
| [05000930](05000930/README.md) | Nichols House | Trinidad | `ec2ad32b-5035-4018-ac28-f4e0cc0a55e3` | held | HELD | 2.8 |
| [06000950](06000950/README.md) | Zion's German Lutheran Church | Trinidad | `7c9915a7-b46d-4d0d-b37b-d47d2d2fff11` | held | HELD | 3.0 |
| [07000673](07000673/README.md) | Aultman House | Trinidad | `1f1cfcb6-2444-45fd-8706-6fa0d23a0209` | held | HELD | 3.1 |
| [07001277](07001277/README.md) | East Street School | Trinidad | `e4971209-464e-4533-8821-d948e6dfb97e` | held | HELD | 2.8 |
| [08000740](08000740/README.md) | White School | Kim | `dd2727e9-c11b-408c-92c9-5a84194db32c` | held | HELD | 3.2 |
| [08000764](08000764/README.md) | Pleasant Valley School | Branson | `3d513f88-ae92-4994-9a99-7d159b2349aa` | held | HELD | 3.4 |
| [09000869](09000869/README.md) | McCormick House | Trinidad | `d2687ec2-4990-4b66-b728-509f9b67d528` | held | HELD | 3.2 |
| [09001120](09001120/README.md) | 7-D School | Branson | `bc2c7da0-5da5-4823-96ed-99793843fed3` | finished | PASS | 3.5 |
| [09001275](09001275/README.md) | Latuda, Frank, House | Trinidad | `cdf0ba7d-d018-4a17-a472-383475ff214f` | held | HELD | 3.5 |
| [14000059](14000059/README.md) | Emerick, Charles, House | Trinidad | `ab4bd633-e34b-414c-a78c-279d1e033117` | held | HELD | 3.2 |
| [70000165](70000165/README.md) | Baca House and Outbuilding | Trinidad | `b56f095d-3603-49ee-9c48-73b3aa2ad777` | held | HELD | 2.8 |
| [70000166](70000166/README.md) | Bloom, Frank G., House | Trinidad | `daef43a9-bf26-4fdd-a182-cedb8e995d60` | held | HELD | 3.2 |
| [72000275](72000275/README.md) | Jaffa Opera House | Trinidad | `5a4d4602-5a36-43e2-a28c-5deb3e86ae54` | held | HELD | 3.1 |
| [86000188](86000188/README.md) | US Post Office--Trinidad Main | Trinidad | `dabd1f91-f7c2-4560-8c82-4c3455a5091b` | held | HELD | 2.9 |
| [95000438](95000438/README.md) | Carnegie Public Library | Trinidad | `39caf345-aa3a-4c95-82be-5fd287378684` | held | HELD | 3.2 |
| [95001246](95001246/README.md) | First Christian Church | Trinidad | `24b33534-d454-45a3-95d8-1d6305fa4682` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 00001047 Rourke Ranch Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 07000342 Kim Schools — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100004628 Our Lady of Guadalupe Church and Medina Cemetery — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 14000950 Monument Lake Park Building and Hatchery Complex — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 73000482 Corazon de Trinidad — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85000083 Cokedale Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85000216 Bridge over Burro Canon — status unmatched, held: structure: tier S, never forced into a building footprint
- 85001328 Ludlow Tent Colony Site — status unmatched, held: site: tier S, never forced into a building footprint
