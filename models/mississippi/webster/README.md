# Webster County, Mississippi — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `mississippi-webster-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 1 · census refs without sculpt: 2
- Index counts: `{"entries": 3, "finished": 0, "held": 1, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [84002448](84002448/README.md) | Wood Home for Boys | Mathiston | `1cb48de1-4fde-42c2-bd62-43599ad47ce4` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

- 100005671 Pittman Log House — status unmatched, held: no footprint; nomination not digitized, no description found (Pittman Log House)
- 11000472 Eupora Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
