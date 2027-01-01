# Lac Qui Parle County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-lac_qui_parle-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 9 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 9, "finished": 2, "held": 4, "queued": 0, "unmatched": 3, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [82002978](82002978/README.md) | Commercial Bank Building | Dawson | `d42ddbdd-8d4c-4766-8243-a3cad18e2092` | finished | PASS | 3.6 |
| [85001759](85001759/README.md) | Lac qui Parle County Courthouse | Madison | `a98a55f7-0058-4156-be8d-d50d730a3276` | finished | PASS | 3.5 |
| [85001770](85001770/README.md) | Dawson Carnegie Library | Dawson | `cd9c7dc7-2792-4096-b4cb-a7fa207dcb25` | held | HELD | 3.3 |
| [85001823](85001823/README.md) | Madison Carnegie Library | Madison | `fbaeae23-b774-402d-a34c-596af03f541a` | held | HELD | 3.0 |
| [86001348](86001348/README.md) | Louisburg School | Louisburg | `a8b2cd54-766b-432c-bd5b-4ee2d39fd613` | held | HELD | 3.3 |
| [95000615](95000615/README.md) | Dawson Armory and Community Building | Dawson | `fbeb51ee-f30d-4d68-8ea5-7a4105736dbd` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 73000981 Camp Release State Monument — status unmatched, held: site: tier S, never forced into a building footprint
- 85001820 Madison City Hall — status unmatched, held: documented 57x129ft ~683m2, nearest 153.5m2, no candidate >212m2; demolished/replaced or footprint missing
- 91001055 Lac qui Parle State Park WPA/Rustic Style Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
