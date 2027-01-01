# Carter County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-carter-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 24 · sculpt scripts: 12 · census refs without sculpt: 12
- Index counts: `{"entries": 24, "finished": 4, "held": 8, "queued": 0, "unmatched": 12, "publishableRefs": 4}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000620](00000620/README.md) | Ardmore Carnegie Library | Ardmore | `8ab0b683-b993-4748-b165-93ccdeb196bf` | held | HELD | 3.3 |
| [06000117](06000117/README.md) | Ardmore Municipal Auditorium | Ardmore | `d4acac16-9d93-4931-b548-2284c60821ee` | held | HELD | 3.5 |
| [13000703](13000703/README.md) | Turner House | Ardmore | `0c2c9781-20fe-4ac5-b192-bc88e087c395` | held | HELD | 2.9 |
| [82003671](82003671/README.md) | Oklahoma, New Mexico and Pacific Railroad Depot | Ardmore | `92e0e67c-9449-47ba-af5a-e935dae5d698` | held | HELD | 3.5 |
| [82003672](82003672/README.md) | Sayre-Mann House | Ardmore | `612cbd0d-a409-4a6f-816d-88b60675a476` | finished | PASS | 3.6 |
| [84002978](84002978/README.md) | Black Theater of Ardmore | Ardmore | `99a78845-906e-4b7b-aea3-33b747813f6a` | held | HELD | 3.5 |
| [84002985](84002985/README.md) | Dunbar School | Ardmore | `099251e8-348a-4f47-bdb2-ea36a2f75b4a` | held | HELD | 3.3 |
| [85000678](85000678/README.md) | Carter County Courthouse | Ardmore | `b4f0b3c9-4609-4982-b023-704ed68be4a0` | held | HELD | 3.5 |
| [85002518](85002518/README.md) | Healdton Oil Field Bunk House | Wilson | `95ee6ebb-76c4-4938-8383-6329aee1b106` | held | HELD | 3.0 |
| [86001133](86001133/README.md) | Johnson Home | Ardmore | `de5be771-1aa3-4d6c-a3b2-2cc5c8eb739b` | finished | PASS | 3.5 |
| [94000280](94000280/README.md) | Healdton Armory | Healdton | `d6e7fa48-9e46-4b54-92b7-573bfb703e94` | finished | PASS | 3.5 |
| [94001519](94001519/README.md) | Bethel Missionary Baptist Church | Tatums | `bd4c51c5-a34e-4a16-8aeb-d3ded56c80b0` | finished | PASS | 3.5 |

## Census refs without a sculpt script yet

- 01001097 Lake Murray State Park — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 03000877 Dornick Hills Country Club — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 04001331 Ardmore Historic Commercial District (Boundary Increase and Decrease) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 06000118 Hardy Murphy Coliseum — status unmatched, held: no defensible footprint: nearest candidate 0.0m score 107.2
- 06001111 Central Park Bandstand — status unmatched, held: structure: tier S, never forced into a building footprint
- 07001266 Choctaw, Oklahoma and Gulf Railroad Viaduct — status unmatched, held: structure: tier S, never forced into a building footprint
- 100005859 Young Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 77001090 Brady Cabin — status unmatched, held: no defensible footprint: nearest candidate 312.9m score 0.0
- 83002080 Ardmore Historic Commercial District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84002981 Douglass High School Auditorium — status unmatched, held: no defensible footprint: nearest candidate 0.0m score 90.0
- 85001800 Zaneis School Teacher's Dormitory — status unmatched, held: no defensible footprint: nearest candidate 2.1m score 37.9
- 86001132 Galt--Franklin Home — status unmatched, held: no defensible footprint: nearest candidate 258.4m score 0.0
