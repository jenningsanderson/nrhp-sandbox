# Jackson County, Kansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `kansas-jackson-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 5, "finished": 0, "held": 2, "queued": 0, "unmatched": 3, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100004924](100004924/README.md) | Delia State Bank | Delia | `69c8441c-a639-44a2-81d6-d5516788e85e` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2 = 3.2'}] |
| [100010299](100010299/README.md) | Hotel Josephine | Holton | `f6cf7049-c215-48ff-84f6-c6b058309d3c` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3/2 = 3.1'}] |

## Census refs without a sculpt script yet

- 01000187 McFadden House — status unmatched, held: merged strip footprint
- 09000351 Holton Bath House — status unmatched, held: fragmented footprint
- 77000581 State Bank of Holton — status unmatched, held: merged courthouse-square block
