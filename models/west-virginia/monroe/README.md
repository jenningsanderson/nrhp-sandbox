# Monroe County, West-Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-monroe-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 25 · sculpt scripts: 7 · packages built: 7 · package failures: 0 · census refs without sculpt: 18
- Index counts: `{"entries": 25, "finished": 5, "held": 2, "queued": 2, "unmatched": 16, "publishableRefs": 5}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100007164](100007164/README.md) | Dry Pond School | Lindside | `40379af1-0eac-485a-acfe-d727c9017712` | held | HELD | [{'label': 'Final', 'scores': '3/3/2.5/3.5/2.5 = 2.90'}, {'label': 'Final', 'scores': '3/3/3/3.5/2.5 = 3.00'}] |
| [100009143](100009143/README.md) | Waiteville School | Waiteville | `60b85da7-4d43-48cc-9526-271590db32e0` | held | HELD | [{'label': 'Final', 'scores': '3/3.5/3/2.5/2.5 = 2.90'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [74002016](74002016/README.md) | Rehoboth Church | Union | `4708fa77-3889-4ef9-867d-4a1a8892e348` | finished | PASS | [{'label': 'Final', 'scores': '4/3.5/3.5/3.5/3 = 3.50'}] |
| [76001942](76001942/README.md) | Elmwood | Union | `794d9137-6c7c-4222-b75c-4a4f06cf3d8e` | finished | PASS | [{'label': 'Final', 'scores': '4/3.5/3/4/3 = 3.50'}] |
| [84003634](84003634/README.md) | Estill, Wallace, Sr., House | Union | `80f25093-016e-46ca-a371-f841570a7a47` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/2.5/3.5 = 3.30'}, {'label': 'Final', 'scores': '3.5/3.5/4/3.5/3.5 = 3.60'}] |
| [85001415](85001415/README.md) | Echols, Brig. Gen. John, House | Union | `94fabeb8-b87d-4dd7-99c8-8fbf2881ca3d` | finished | PASS | [{'label': 'Final', 'scores': '4/3.5/3/4/3 = 3.50'}] |
| [93001358](93001358/README.md) | Byrnside--Beirne--Johnson House | Union | `f8988fd0-346a-4468-bd40-ec068b0b2c3e` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/2.5/3.5/3 = 3.20'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3 = 3.40'}, {'label': 'Final', 'scores': '4/3.5/4/3.5/3 = 3.60'}] |

## Census refs without a sculpt script yet

- 00000777 Sunset Hill — status unmatched, held: no candidate footprint within 300m of NRHP point
- 06000899 Miller--Pence Farm — status unmatched, held: no candidate footprint within 300m of NRHP point
- 70000659 Old Sweet Springs — status unmatched, held: no defensible footprint: nearest candidate 7.7m score 32.3
- 74002017 Spring Valley Farm — status unmatched, held: no defensible footprint: nearest candidate 12.6m score 27.4
- 75001895 Indian Creek Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 77001378 Walnut Grove — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 81000605 Laurel Creek Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 85003412 Salt Sulphur Springs Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88001857 Cook's Mill — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 90001844 Union Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 91000452 Lynnside Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 91000453 McNeer House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 91001733 Caperton, William Gaston, Jr., House — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92000901 Spring Valley Farm (Boundary Increase) — status unmatched, held: no defensible footprint: nearest candidate 186.1m score 30.0
- 93000226 Reed's Mill — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 95000872 Campbell, Clarence, House — status unmatched, held: no defensible footprint: nearest candidate 20.0m score 20.0
- 98001472 Nickell Homestead and Mill — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 99000290 Pickaway — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
