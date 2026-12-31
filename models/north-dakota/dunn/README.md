# Dunn County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-dunn-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 3, "finished": 1, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [15000422](15000422/README.md) | Independence Congregational Church | Mandaree | `10f65ce7-b298-443a-820a-dd824c3da2d8` | held | HELD | 3.0 |
| [86000161](86000161/README.md) | Saints Peter and Paul Church | New Hradec | `58a652a6-78e5-4bd2-9e83-f87fd18cb7a6` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 79001772 Hutmacher Farm — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
