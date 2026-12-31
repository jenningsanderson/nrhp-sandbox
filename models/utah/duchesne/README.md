# Duchesne County, Utah — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `utah-duchesne-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 4, "finished": 0, "held": 2, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100001638](100001638/README.md) | Myton Presbyterian Church | Myton | `59720df5-040b-4319-8969-bae0ca4d6859` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/2/2 = 2.20'}, {'label': 'Re-Judge', 'scores': '3/3/3/4/2 = 3.00'}] |
| [99001294](99001294/README.md) | Indian Canyon Ranger Station | Duchesne | `138171c4-6e48-439f-b0c8-9049601552d6` | held | HELD | [{'label': 'Final', 'scores': '2/2/2/2/2 = 2.00'}, {'label': 'Re-Judge', 'scores': '3/2/3/4/2 = 2.80'}] |

## Census refs without a sculpt script yet

- 92000463 Simmons Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 99001293 Stockmore Ranger Station — status unmatched, held: Stockmore Ranger Station (c.1914 crosswing dwelling + outbuildings, Tabiona area) has zero Overture candidates within range - remote station absent from Overture 2026-12-16.0.
