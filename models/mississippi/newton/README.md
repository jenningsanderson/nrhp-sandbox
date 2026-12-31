# Newton County, Mississippi — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `mississippi-newton-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 4 · census refs without sculpt: 2
- Index counts: `{"entries": 6, "finished": 1, "held": 3, "queued": 0, "unmatched": 2, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [07000148](07000148/README.md) | Newton County American Legion Post No. 89 Hut | Decatur | `290fe221-79b0-4ece-b180-d832d50a065a` | held | HELD | 3.3 |
| [100003952](100003952/README.md) | McElroy-Hoye House | Newton | `6cf79d1b-8210-4461-af18-8b369908cd1e` | finished | PASS | 3.5 |
| [90001076](90001076/README.md) | Alabama and Vicksburg Railroad Depot | Newton | `be4dd8f0-d335-4ebd-8981-9385b68c686a` | held | HELD | 3.3 |
| [99000838](99000838/README.md) | Boler's Inn | Union | `2b7efa43-2b81-43db-8459-82a0ee93d000` | held | HELD | 3.1 |

## Census refs without a sculpt script yet

- 04000217 Chunky River Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 80002295 Newton West Church Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
