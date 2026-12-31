# Kiowa County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-kiowa-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 2 · census refs without sculpt: 5
- Index counts: `{"entries": 7, "finished": 0, "held": 2, "queued": 0, "unmatched": 5, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [13000605](13000605/README.md) | Crow--Hightower House | Eads | `5f12f98d-e9c8-4d03-b91e-c2c6ab6caf6d` | held | HELD | 3.3 |
| [13000607](13000607/README.md) | Eads School Gymnasium | Eads | `001177c9-3117-4e60-8d05-bd842cd06d5f` | held | HELD | 2.8 |

## Census refs without a sculpt script yet

- 01001055 Sand Creek Massacre Site — status unmatched, held: site: tier S, never forced into a building footprint
- 07001248 American Legion Hall — status unmatched, held: no defensible footprint: nearest candidate 14.7m score 25.3
- 13000606 Eads Community Church — status unmatched, held: no candidate footprint within 300m of NRHP point
- 13000608 Hotel Holly--Haswell Hotel — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 16000637 Sand Creek Massacre Site (Boundary Increase) — status unmatched, held: site: tier S, never forced into a building footprint
