# Stevens County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-stevens-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 6, "finished": 0, "held": 4, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [82003060](82003060/README.md) | Stanton, Lewis H., House | Morris | `8942e95b-27e2-4ee5-ae97-ec3430cb977f` | held | HELD | 2.5 |
| [83000942](83000942/README.md) | Alberta Teachers House | Alberta | `5f921b5a-af58-431e-9032-0f17eeb858a8` | held | HELD | 2.7 |
| [83000943](83000943/README.md) | Morris Carnegie Library | Morris | `308ec22e-29e3-4a96-8890-b2f98ba9457c` | held | HELD | 2.4 |
| [84001696](84001696/README.md) | Morris Industrial School for Indians Dormitory | Morris | `98dbf47a-feda-410f-8d2c-38a08c524cd2` | held | HELD | 2.8 |

## Census refs without a sculpt script yet

- 02001707 West Central School of Agriculture and Experiment Station Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 04000532 Morris High School — status unmatched, held: site/no candidates, census only
