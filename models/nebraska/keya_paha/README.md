# Keya Paha County, Nebraska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `nebraska-keya_paha-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 2 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 2, "finished": 0, "held": 1, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [86003377](86003377/README.md) | Keya Paha County High School | Springview | `8114ed81-ae80-4ae7-9483-b87b76b7f270` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/4/2 = 2.8'}] |

## Census refs without a sculpt script yet

- 92000774 Lewis Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
