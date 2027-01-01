# Huerfano County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-huerfano-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 10 · sculpt scripts: 8 · census refs without sculpt: 2
- Index counts: `{"entries": 10, "finished": 0, "held": 8, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [05001200](05001200/README.md) | Huerfano County High School | Walsenburg | `b86169e8-1502-431e-8f1d-8d562c785fbe` | held | HELD | 3.2 |
| [100005435](100005435/README.md) | Smith, Edwin L. Building | La Veta | `8d9b17ac-c9f8-4ea9-b1f6-d08e312e5245` | held | HELD | 2.7 |
| [100011000](100011000/README.md) | Oxford Hotel | Walsenburg | `23c9a3a4-d4b4-4c76-8410-79c2a72eb92f` | held | HELD | 2.5 |
| [100011507](100011507/README.md) | Walsenburg Mercantile | Walsenburg | `b3e26910-cf5a-4b88-a0ad-b8c2a2c9a9a0` | held | HELD | 2.7 |
| [73000476](73000476/README.md) | Huerfano County Courthouse and Jail | Walsenburg | `4e927a3a-5d1c-4a75-8624-f7b7fa7bc486` | held | HELD | 2.8 |
| [80000902](80000902/README.md) | La Veta Pass Narrow Gauge Railroad Depot | La Veta | `c69014e6-c0a8-4fb9-90de-d5599a31739c` | held | HELD | 2.9 |
| [86002950](86002950/README.md) | Francisco Plaza | Le Veta | `89f71dc3-9e7a-49a0-8659-2882d04d8da6` | held | HELD | 2.8 |
| [93001376](93001376/README.md) | Lamme Hospital | La Veta | `8ad90918-04ec-4019-a3f9-078e9b1046c8` | held | HELD | 3.1 |

## Census refs without a sculpt script yet

- 02001134 Maitland Arroyo Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 11000607 Veta Pass — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
