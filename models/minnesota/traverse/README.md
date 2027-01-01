# Traverse County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-traverse-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 5, "finished": 0, "held": 2, "queued": 0, "unmatched": 3, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [11000470](11000470/README.md) | District No. 44 School | Campbell | `e34730b1-e788-4b93-995a-522bb1ce9b86` | held | HELD | 3.4 |
| [85001818](85001818/README.md) | Chicago, Milwaukee, and St. Paul Depot | Wheaton | `10d944f8-62c4-4457-bb6d-27e5456c2601` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 85001762 Browns Valley Carnegie Public Library — status unmatched, held: building unmatched: nearest candidate 67.2m score0, no defensible footprint
- 85001774 Larson's Hunters Resort — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86001672 Fort Wadsworth Agency and Scout Headquarters Building — status unmatched, held: building unmatched: zero candidates; log building moved, nomination cached
