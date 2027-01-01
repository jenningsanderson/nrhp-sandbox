# Lake Of The Woods County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-lake_of_the_woods-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 3, "finished": 0, "held": 1, "queued": 0, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [05000809](05000809/README.md) | Canadian National Railways Depot | Baudette | `2ba01e1e-ed4c-4752-a67a-cfdd9c03679b` | held | HELD | 2.3 |

## Census refs without a sculpt script yet

- 73000982 Northwest Point — status unmatched, held: site: tier S, never forced into a building footprint
- 94001080 Norris Camp — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
