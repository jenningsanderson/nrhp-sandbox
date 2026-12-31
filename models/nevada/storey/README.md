# Storey County, Nevada — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `nevada-storey-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 11 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 11, "finished": 2, "held": 4, "queued": 0, "unmatched": 5, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [93000684](93000684/README.md) | Piper--Beebe House | Virginia City | `c033e7fa-4e23-4bf1-9a30-87e0470dddf3` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/2 = 3.60'}] |
| [93000687](93000687/README.md) | Prescott, C. J., House | Virginia City | `680c8237-3937-422d-81cb-fd9594784960` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/4/3/2 = 3.00'}] |
| [93000688](93000688/README.md) | Parish House | Virginia City | `ebd0dba5-506b-4791-9d6a-c3a71e21008d` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/4/3/3/2 = 3.00'}] |
| [93000689](93000689/README.md) | Chollar Mansion | Virginia City | `5720dbe2-d1d1-4866-833f-c77ec1fc466d` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/4 = 3.80'}] |
| [97000217](97000217/README.md) | Piper's Opera House | Virginia City | `c2954d54-383c-43ca-a0d1-788bbb862553` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2/3 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/3 = 3.00'}] |
| [98001086](98001086/README.md) | King--McBride Mansion | Virginia City | `465e6ff8-99f8-4c3d-8110-0004b4e8348a` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/4/4/3/4 = 3.80'}] |

## Census refs without a sculpt script yet

- 11000254 Piper, Henry, House — status unmatched, held: no defensible footprint: nearest 31.5m complex polygon ~2x expected size, others named other buildings; photos not digitized
- 66000458 Comstock Cemeteries — status unmatched, held: site: tier S, never forced into a building footprint
- 78001727 Derby Diversion Dam — status unmatched, held: structure: tier S, never forced into a building footprint
- 92001162 Marlette Lake Water System — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 95001231 McCarthy House — status unmatched, held: no defensible footprint: top candidate named Storey County Sheriff's Office, next named other buildings; all rejected by name+size
