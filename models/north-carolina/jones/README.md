# Jones County, North-Carolina — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-carolina-jones-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census refs: 8 · index entries: 8 · sculpt scripts: 2 · canonical packaged scripts/models: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 6
- Index counts: `{"entries": 8, "finished": 0, "held": 2, "queued": 0, "unmatched": 6, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [72000966](72000966/README.md) | Grace Episcopal Church | Trenton | `db8438a0-c49c-4277-9ade-2c02c94e54a3` | held | HELD | 3.2 |
| [85000904](85000904/README.md) | Lavender, Bryan, House | Pollocksville | `99bb6072-d5c9-44fe-9c7d-17129d235e6d` | held | HELD | 3.0 |

## Census refs without a sculpt script yet

- 71000598 Foscue Plantation House — status unmatched, held: no candidate footprint within 300m of NRHP point
- 71000599 Sanderson House — status unmatched, held: no defensible footprint: nearest candidate 152.3m score 0.0
- 74001356 Eagle Nest — status unmatched, held: no candidate footprint within 300m of NRHP point
- 74001357 Trenton Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 89002155 Bryan--Bell Farm — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 98000197 Foscue and Simmons Plantations — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
