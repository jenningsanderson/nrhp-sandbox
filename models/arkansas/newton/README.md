# Newton County, Arkansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `arkansas-newton-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 14 · sculpt scripts: 3 · census refs without sculpt: 11
- Index counts: `{"entries": 14, "finished": 3, "held": 0, "queued": 0, "unmatched": 11, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [94001412](94001412/README.md) | Newton County Courthouse | Jasper | `8e04f1db-1911-4466-bd61-29486dd0e7b8` | finished | PASS | 3.8 |
| [94001414](94001414/README.md) | Newton County Jail | Jasper | `45bb159a-11d6-4639-b9f5-28a320644db2` | finished | PASS | 3.8 |
| [99001470](99001470/README.md) | May Farmstead | Bass | `45a980ce-942c-485f-9ff6-27453d05a03c` | finished | PASS | 4.0 |

## Census refs without a sculpt script yet

- 09001255 Jasper Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100005991 Flowers Cabin — status unmatched, held: no candidate footprint within 300m of NRHP point
- 100009410 Valley Y Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74000482 Villines Mill — status unmatched, held: no defensible footprint: nearest candidate 162.7m score 30.0
- 87000110 Big Buffalo Valley Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87001029 Parker--Hickman Farm Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 90000509 Buffalo River Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 90000519 Harp Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 92001345 Dr. Hudson Sanitarium Agricultural Building Historic District — status unmatched, held: no defensible footprint: nearest candidate 57.8m score 30.0
- 95000647 Little Buffalo River Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 98000956 Jones, Gould, Reservoir — status unmatched, held: structure: tier S, never forced into a building footprint
