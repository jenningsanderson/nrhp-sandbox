# McIntosh County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-mcintosh-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 14 · sculpt scripts: 9 · census refs without sculpt: 5
- Index counts: `{"entries": 14, "finished": 2, "held": 7, "queued": 0, "unmatched": 5, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100011715](100011715/README.md) | Baccus House | Vernon | `987dedd9-2d3d-4e84-b436-0baf27e92f2c` | held | HELD | 2.4 |
| [84000462](84000462/README.md) | Methodist Episcopal Church, South | Checotah | `a5cb3caa-fbd6-4553-af32-a7673a3d095f` | held | HELD | 2.5 |
| [84003152](84003152/README.md) | Rock Front | Vernon | `652c4f2a-6420-4162-8b85-4ebd244df257` | finished | PASS | 3.6 |
| [85000683](85000683/README.md) | McIntosh County Courthouse | Eufaula | `6bc0c5f9-aad2-4f92-9423-46cdc3bc3d67` | held | HELD | 2.5 |
| [85000684](85000684/README.md) | Cooper, C. L., Building | Eufaula | `8ce44e90-3aaa-4721-be82-019a8c5df258` | held | HELD | 2.9 |
| [91001371](91001371/README.md) | Checotah MKT Depot | Checotah | `a445a69a-d164-42af-9d03-bf253a281be1` | finished | PASS | 3.6 |
| [94000481](94000481/README.md) | Eufaula Armory | Eufaula | `ee6a971a-738c-43a5-a53c-e8f2c5b4c2a5` | held | HELD | 3.2 |
| [96000979](96000979/README.md) | Tabor House | Checotah | `82d48ba8-12d6-4b64-9f9a-6e5717866c08` | held | HELD | 3.2 |
| [98000733](98000733/README.md) | Checotah City Hall | Checotah | `e0201e38-73d4-42b4-8546-bf5466252bbc` | held | HELD | 3.1 |

## Census refs without a sculpt script yet

- 01000660 Oklahoma Odd Fellows Home at Checotah — status unmatched, held: no defensible footprint: nearest candidate 256.5m score 0.0
- 70000848 Honey Springs Battlefield — status unmatched, held: site: tier S, never forced into a building footprint
- 82003688 Checotah Business District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82003689 First Soil Conservation District Dedication Site — status unmatched, held: site: tier S, never forced into a building footprint
- 88000400 Eufaula Business District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
