# Bleckley County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-bleckley-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 0
- Index counts: `{"entries": 3, "finished": 0, "held": 3, "queued": 0, "unmatched": 0, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03000704](03000704/README.md) | Cochran Municipal Building and School | Cochran | `c154c409-9128-49f5-b0ca-1343201fcb59` | held | HELD | [{'label': 'Final', 'scores': '2/2/2/3/2 = 2.20'}] |
| [80000975](80000975/README.md) | Bleckley County Courthouse | Cochran | `8f51fb9a-4b01-4f3c-9d49-ffad27b0d4b3` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}] |
| [83000184](83000184/README.md) | Hillcrest | Cochran | `d6cafdba-5f84-44af-92ca-0e310f30d0cd` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/3/2 = 2.60'}] |
