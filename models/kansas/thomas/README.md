# Thomas County, Kansas — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `kansas-thomas-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 4, "finished": 0, "held": 3, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03001259](03001259/README.md) | Colby City Hall | Colby | `4e96440a-c652-4230-8cbe-3d60e522fdcd` | held | PASS | 3.8 |
| [03001260](03001260/README.md) | Colby Community High School | Colby | `fc01d13f-8969-4519-8151-cee0bab066cf` | held | HELD | [{'label': 'Final', 'scores': '2/3/2/3/2 = 2.40'}] |
| [76000842](76000842/README.md) | Thomas County Courthouse | Colby | `1b8494cc-da47-4d84-aea8-4858eb980ec6` | held | HELD | [{'label': 'Final', 'scores': '3/3.5/3.5/3/4 = 3.4'}] |

## Census refs without a sculpt script yet

- 12001122 St. Thomas Hospital — status unmatched, held: NRHP point erroneous ~500km east, needs rematch Colby
