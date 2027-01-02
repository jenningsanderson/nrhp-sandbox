# Mitchell County, North-Carolina — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-carolina-mitchell-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census refs: 9 · index entries: 9 · sculpt scripts: 3 · canonical packaged scripts/models: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 6
- Index counts: `{"entries": 9, "finished": 0, "held": 3, "queued": 0, "unmatched": 6, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02000112](02000112/README.md) | Gunter Building | Spruce Pine | `37630a99-3469-427d-98e3-4e2307fe7aa6` | held | HELD | 3.0 |
| [79001736](79001736/README.md) | Mitchell County Courthouse | Bakersville | `3bffcdfe-4ec5-43e5-854b-25e337b89b6f` | held | HELD | 3.1 |
| [99000272](99000272/README.md) | Church of the Resurrection | Little Switzerland | `d43daa96-d61e-4b50-9b80-e1ed703f0525` | held | HELD | 2.8 |

## Census refs without a sculpt script yet

- 03000855 Downtown Spruce Pine Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 03001270 Penland School Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 12000214 Penland Post Office and General Store — status unmatched, held: no defensible footprint: nearest candidate 158.4m score 0.0
- 88001051 Willis, Henry, House — status unmatched, held: no candidate footprint within 300m of NRHP point
- 90001859 Peterson, John N., Farm — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 98001385 Dellinger Mill — status unmatched, held: no defensible footprint: nearest candidate 92.1m score 0.0
