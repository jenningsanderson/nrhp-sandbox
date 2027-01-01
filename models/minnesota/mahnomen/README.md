# Mahnomen County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-mahnomen-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 3, "finished": 0, "held": 2, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [84001488](84001488/README.md) | Mahnomen County Courthouse | Mahnomen | `f8de17b2-f915-4946-8a35-fbb19fc50f02` | held | HELD | 1.9 |
| [88003011](88003011/README.md) | Mahnomen City Hall | Mahnomen | `69fd8e84-317a-4c70-9bca-91c51b5a68e4` | held | HELD | 2.3 |

## Census refs without a sculpt script yet

- 89000077 Mahnomen County Fairgrounds Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
