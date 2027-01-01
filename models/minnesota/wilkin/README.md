# Wilkin County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-wilkin-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 7 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 7, "finished": 2, "held": 3, "queued": 0, "unmatched": 2, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [80002182](80002182/README.md) | Wilkin County Courthouse | Breckenridge | `f2ca6e5a-0212-41dc-be09-e5547965d50f` | finished | PASS | 3.5 |
| [80002184](80002184/README.md) | Femco Farm No. 2 | Kent | `d56615b5-884a-4174-8e6a-3b5afccdcb6d` | held | HELD | 2.9 |
| [80002187](80002187/README.md) | Peet, David N., Farmstead | Wolverton | `b93b8eb8-7ff6-49c2-9b3c-f08b0cb82ee7` | held | HELD | 3.2 |
| [80002188](80002188/README.md) | Wolverton Public School | Wolverton | `af6c9c2b-0672-4ee8-89d8-da91badfdac5` | finished | PASS | 3.6 |
| [96000174](96000174/README.md) | Johnson, J. A., Blacksmith Shop | Rothsay | `2e8fd9fc-29d3-4634-bfd8-227518141fe6` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 80002183 Stiklestad United Lutheran Church — status unmatched, held: no defensible footprint: nearest candidate 33.2m score 6.8
- 80002186 Tenney Fire Hall — status unmatched, held: no candidate footprint within 300m of NRHP point
