# Long County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-long-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 3, "finished": 0, "held": 2, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [80001107](80001107/README.md) | Long County Courthouse | Ludowici | `db284d48-27d0-446d-ad35-4a5181b9aa73` | held | HELD | [{'label': 'Final', 'scores': '2/3/3/3/2 = 2.60'}] |
| [87001357](87001357/README.md) | Walthourville Presbyterian Church | Walthourville | `8f4c88fb-cf0b-45df-9c87-c9ab4098fe17` | held | PASS | [{'label': 'Final', 'scores': '4/3/4/4/3 = 3.60'}] |

## Census refs without a sculpt script yet

- 84001153 Ludowici Well Pavilion — status unmatched, held: structure: tier S, never forced into a building footprint
