# Clark County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-clark-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 3 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 1
- Index counts: `{"entries": 3, "finished": 0, "held": 2, "queued": 0, "unmatched": 1, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [89001991](89001991/README.md) | Spencer Rock House | Spencer | `61022a7a-6911-426c-a0f8-a077044e6677` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.5/3.5/3.0/3.0 = 3.20'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3/2.5 = 3.20'}] |
| [93000387](93000387/README.md) | St. James' Episcopal Mission Church | Dubois | `58feb47f-5732-48d0-8e45-a3f904ce85c0` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}, {'label': 'Final', 'scores': '4/3.5/4/3.5/2.5 = 3.50'}] |

## Census refs without a sculpt script yet

- 89001081 Camas Meadow Camp and Battle Sites — status unmatched, held: site: tier S, never forced into a building footprint
