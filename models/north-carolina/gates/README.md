# Gates County, North-Carolina — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-carolina-gates-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census refs: 10 · index entries: 10 · sculpt scripts: 5 · canonical packaged scripts/models: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 10, "finished": 0, "held": 5, "queued": 0, "unmatched": 5, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [06000868](06000868/README.md) | Eure--Roberts House | Gatesville | `27287446-6941-43d7-8fd0-753ce99e6f2d` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3/3 = 3.30'}] |
| [11000621](11000621/README.md) | Reid's Grove School | Gatesville | `a4e340a4-3de1-4d4c-aa08-a66fa9da827a` | held | HELD | 2.8 |
| [72000963](72000963/README.md) | Elmwood Plantation | Gatesville | `e1e7cca6-dfc0-48bc-a545-319e097e76c1` | held | HELD | 2.4 |
| [76001325](76001325/README.md) | Gates County Courthouse | Gatesville | `8c6b89fc-c975-4c2a-9cc3-7091fa5fd030` | held | HELD | 2.4 |
| [82003454](82003454/README.md) | Freeman House | Gates | `cd610a2f-ef8d-4de7-aec4-0e9fa2f3eb0f` | held | HELD | 2.9 |

## Census refs without a sculpt script yet

- 00000881 Rountree Family Farm — status unmatched, held: no Overture candidates near NRHP point; farm complex (two houses) not in footprint data
- 09000332 Sunbury High School — status unmatched, held: nearest candidate 96.7m score 0; NRHP point ~500m east of published school coordinates, no defensible footprint in candidates
- 84002310 Roberts-Carter House — status unmatched, held: destroyed by tornado 1984 (same year as listing); only candidate 82.3m is not the house
- 86000407 Buckland — status unmatched, held: no Overture candidates; NRHP point ~700m from published Buckland coordinates
- 99001333 Freeman, Joseph, Farm — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
