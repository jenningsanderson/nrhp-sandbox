# Taylor County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-taylor-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 5, "finished": 2, "held": 0, "queued": 0, "unmatched": 3, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [82002482](82002482/README.md) | Ricks, Ferdinand A., House | Reynolds | `ed6a70ff-9660-4c45-ba29-e1fcc0215d82` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/4 = 4.00'}] |
| [95000719](95000719/README.md) | Taylor County Courthouse | Butler | `dc47b7d5-386a-4bd9-af71-6f6786f05c3d` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/5 = 4.20'}] |

## Census refs without a sculpt script yet

- 01000941 Union Methodist Church Cemetery--Hays Campground Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 04001466 Butler Downtown Historic district — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 08001248 Mauk School — status unmatched, held: named candidates rejected, point 199m off
