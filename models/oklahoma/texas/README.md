# Texas County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-texas-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 17 · sculpt scripts: 8 · census refs without sculpt: 9
- Index counts: `{"entries": 17, "finished": 2, "held": 6, "queued": 0, "unmatched": 9, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [07000909](07000909/README.md) | Franklin Hall | Goodwell | `76b7979a-c550-466c-a3ab-beae3329cae4` | finished | PASS | 3.5 |
| [16000376](16000376/README.md) | Hotel Dale | Guymon | `5758e3a8-ff64-4ada-97dd-e5c08e4f638a` | held | HELD | 2.4 |
| [83002129](83002129/README.md) | Adams Woodframe Grain Elevator | Adams | `29e3d90f-4814-4b15-8e7a-1917f06a5e15` | held | HELD | 3.2 |
| [83002130](83002130/README.md) | Baker Woodframe Elevator | Baker | `423ced87-5edd-4dd2-bffc-3c8dd49ff2e7` | held | HELD | 3.2 |
| [83002131](83002131/README.md) | Baker Woodframe Grain Elevator | Baker | `4e48dc84-7c40-4b24-8e50-55968b81ad35` | held | HELD | 3.2 |
| [83002133](83002133/README.md) | Hooker Woodframe Grain Elevator | Hooker | `c115013a-e847-41df-b806-91edc28d3cda` | held | HELD | 3.2 |
| [83002135](83002135/README.md) | Mouser Woodframe Grain Elevator/Collingwood Elevator | Mouser | `4bc1bde0-96b1-413e-84d7-a18e961deb5d` | finished | PASS | 3.6 |
| [84003439](84003439/README.md) | Texas County Courthouse | Guymon | `98153aac-1e35-46b2-bc3f-5d3e7d23648c` | held | HELD | 2.9 |

## Census refs without a sculpt script yet

- 12001040 Baker, Elmer, Barn — status unmatched, held: no defensible footprint: nearest candidate 31.9m score 8.1
- 13000394 Danholt — status unmatched, held: no candidate footprint within 300m of NRHP point
- 83002132 Eva Woodframe Grain Elevator — status unmatched, held: no defensible footprint: nearest candidate 133.8m score 0.0
- 83002134 Hough Woodframe Elevator — status unmatched, held: no defensible footprint: nearest candidate 124.6m score 0.0
- 83002136 Optima Grain Elevator — status unmatched, held: no defensible footprint: nearest candidate 236.7m score 0.0
- 83002137 Tracey Woodframe Grain Elevator — status unmatched, held: no candidate footprint within 300m of NRHP point
- 83004218 CCC Ranch Headquarters — status unmatched, held: no candidate footprint within 300m of NRHP point
- 83004220 Mouser Grain Elevator — status unmatched, held: structure: tier S, never forced into a building footprint
- 84003436 Penick House — status unmatched, held: no candidate footprint within 300m of NRHP point
