# Hinsdale County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-hinsdale-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 6, "finished": 0, "held": 1, "queued": 0, "unmatched": 5, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [05000338](05000338/README.md) | Debs School | Pagosa Springs | `6d30bb7a-b0ee-4e9e-9afc-dfe1cfb1c03b` | held | HELD | 2.9 |

## Census refs without a sculpt script yet

- 08000983 Tobasco Mine and Mill — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100001755 Ute-Ulay Mine and Mill — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 11000219 Lost Trail Station — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78000859 Lake City Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 93000293 Rose Lime Kiln — status unmatched, held: site: tier S, never forced into a building footprint
