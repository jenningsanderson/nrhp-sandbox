# Morgan County, Utah — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `utah-morgan-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 7, "finished": 2, "held": 1, "queued": 0, "unmatched": 4, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [11000757](11000757/README.md) | Morgan Union Pacific Depot | Morgan | `e6ad3b80-1c44-4821-8b4f-1aa3ea867e69` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/3/2 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/3/2/4/2 = 2.80'}] |
| [78002664](78002664/README.md) | Heiner, Daniel, House | Morgan | `18b0fe45-951c-46e7-b0d6-fadded2a17de` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/2/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/3 = 3.80'}] |
| [86000738](86000738/README.md) | Morgan High School Mechanical Arts Building | Morgan | `c3dab170-82a8-4df8-86e4-6e3967dd9856` | finished | PASS | [{'label': 'Final', 'scores': '3/2/3/2/4 = 2.80'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/4 = 4.00'}] |

## Census refs without a sculpt script yet

- 100007519 Morgan Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 11000233 South Round Valley School — status unmatched, held: South Round Valley School (c.1873 stone one-room, 21x33 ft) has no defensible Overture footprint: nearest candidate 102.7 m away (309 m2 golf-course complex), named Round Valley Golf Course Clubhouse 206.7 m rejected by name/size; school footprint absent from Overture 2026-12-16.0.
- 86000737 Morgan Elementary School — status unmatched, held: Morgan Elementary School demolished and removed from NRHP (removal petition 2018, STATUS Removed); nearest trace is 12,571 m2 modern school complex 34.2 m away, not the historic building. No model.
- 89000276 Devil's Gate--Weber Hydroelectric Power Plant Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
