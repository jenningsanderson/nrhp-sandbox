# Washington County, North-Carolina — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-carolina-washington-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census refs: 10 · index entries: 10 · sculpt scripts: 5 · canonical packaged scripts/models: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 10, "finished": 2, "held": 3, "queued": 0, "unmatched": 5, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [70000481](70000481/README.md) | Somerset Place State Historic Site | Creswell | `0cf0aaca-c288-4ff2-8772-cd4ea34796b1` | held | PASS | [{'label': 'Final', 'scores': '4/4/3.5/3.5/3 = 3.6'}] |
| [76001348](76001348/README.md) | Latham House | Plymouth | `077b985c-a8fd-43fa-8b0c-01ce8ddaf219` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4/3.5/3/4.5 = 3.7'}] |
| [76001349](76001349/README.md) | Rehoboth Methodist Church | Skinnersville | `d6a3269d-7c2f-4b23-a3e2-a399c55af44a` | finished | PASS | [{'label': 'Final', 'scores': '4/4.5/3.5/3.5/4.5 = 4.1'}] |
| [79001761](79001761/README.md) | Washington County Courthouse | Plymouth | `991d56c1-f519-436b-9787-83258f32bbcc` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3.5/4/2.5 = 3.3'}] |
| [85000905](85000905/README.md) | Perry-Spruill House | Plymouth | `fcb75f0c-2b33-4994-bbe3-8a07fbbce635` | held | HELD | 2.6 |

## Census refs without a sculpt script yet

- 01000047 Garrett's Island House — status unmatched, held: no candidates; NRHP point ~0.9km east of published coordinates (35.8466,-76.7062), no defensible footprint in candidate set
- 02001112 Creswell Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 07000932 Davenport House — status unmatched, held: no candidates; extant house museum at Mount Tabor Rd, Overture footprint missing in candidate set
- 78001983 Belgrade and St. David's Church — status unmatched, held: no candidates; NRHP point longitude -82.383 is ~6 degrees west of Creswell (-76.383), point error, no candidate set at true location
- 90002140 Plymouth Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
