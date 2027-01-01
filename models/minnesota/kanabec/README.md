# Kanabec County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-kanabec-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 6, "finished": 0, "held": 3, "queued": 0, "unmatched": 3, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100012053](100012053/README.md) | Coin School | Mora | `0bb8ff91-2ad1-476b-a209-0025d92c2ae9` | held | HELD | 3.1 |
| [77000748](77000748/README.md) | Kanabec County Courthouse | Mora | `d4fe28bb-5aa6-4a36-8db0-df646df01e35` | held | HELD | 2.1 |
| [80002083](80002083/README.md) | Williams, C. E., House | Mora | `3681e01a-86d7-462b-9fe9-738dcdea5a6a` | held | HELD | 2.6 |

## Census refs without a sculpt script yet

- 80002084 Zetterberg Company — status unmatched, held: STATUS Removed/delisted in census; not sculpted, presumed demolished/altered
- 80002085 Ann River Logging Company Farm — status unmatched, held: unmatched complex: zero candidates, 10-building farmstead
- 80002087 Ogilvie Watertower — status unmatched, held: structure: tier S, never forced into a building footprint
