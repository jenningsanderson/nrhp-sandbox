# Ellis County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-ellis-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 9 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 6
- Index counts: `{"entries": 9, "finished": 0, "held": 3, "queued": 0, "unmatched": 6, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [83004169](83004169/README.md) | Bank of Gage | Gage | `3df0c924-07c4-4898-9491-344ae8374a50` | held | HELD | [{'label': 'Final', 'scores': '3/3.5/3/3/2 = 2.90'}] |
| [85000681](85000681/README.md) | Ellis County Courthouse | Arnett | `9200e93b-5354-4982-988a-c621fb51e9dd` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3.5/3/3 = 3.20'}] |
| [85000788](85000788/README.md) | Carr, George, Ranch House | Camargo | `f12249b5-851a-437e-9e25-48242cb7f100` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |

## Census refs without a sculpt script yet

- 09000975 Ingle Brothers Broomcorn Warehouse — status unmatched, held: no defensible footprint: nearest candidate 29.8m score 10.2
- 72001063 Grand Town Site — status unmatched, held: site: tier S, never forced into a building footprint
- 78002234 Davison Silo — status unmatched, held: structure: tier S, never forced into a building footprint
- 83004170 First State Bank — status unmatched, held: no defensible footprint: nearest candidate 0.0m score 90.0
- 83004171 Shattuck National Bank Building — status unmatched, held: no defensible footprint: nearest candidate 9.1m score 30.9
- 83004173 Stock Exchange Bank — status unmatched, held: no defensible footprint: nearest candidate 93.0m score 0.0
