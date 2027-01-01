# Braxton County, West-Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-braxton-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 9 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 9, "finished": 2, "held": 3, "queued": 0, "unmatched": 4, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [04000356](04000356/README.md) | Haymond, William Edgar, House | Sutton | `129cbfb9-9e87-4a0e-851b-5a6e904d1019` | held | HELD | [{'label': 'Final', 'scores': '3.0/2.5/3.0/3.0/2.5 = 2.80'}, {'label': 'Final', 'scores': '3.5/3.0/3.5/3.5/2.5 = 3.20'}] |
| [06000902](06000902/README.md) | Smith, Michael, House | Cedarville | `30c6f281-188b-4e84-8411-8be4763341fc` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.0/2.5/2.5/2.5 = 2.70'}, {'label': 'Final', 'scores': '3.5/3.0/3.5/3.5/2.5 = 3.20'}] |
| [79002570](79002570/README.md) | Old Sutton High School | Sutton | `7774bb9c-07b8-4a3b-ac51-8e4d23b47acb` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}, {'label': 'Final', 'scores': '3.5/4.0/3.5/3.5/2.5 = 3.40'}] |
| [84003518](84003518/README.md) | Windy Run Grade School | Telsa | `f5af5057-61ea-48d5-99f8-9514b8cebe2e` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.0/3.0/3.5/3.5 = 3.30'}, {'label': 'Final', 'scores': '4.0/3.5/3.5/3.5/3.5 = 3.60'}] |
| [94000215](94000215/README.md) | Gassaway Depot | Gassaway | `27ddac3b-48cc-40c9-807f-a99adcbd1c7a` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.0/3.0/3.5 = 3.30'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/4.0/3.5 = 3.60'}] |

## Census refs without a sculpt script yet

- 84003510 Cunningham House and Outbuildings — status unmatched, held: no candidate footprint within 300m of NRHP point
- 87001059 Sutton Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 95000254 Burnsville Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 98001430 Weston and Gauley Bridge Turnpike — status unmatched, held: site: tier S, never forced into a building footprint
