# Apache County, Arizona — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `arizona-apache-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 24 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 18
- Index counts: `{"entries": 24, "finished": 1, "held": 5, "queued": 1, "unmatched": 17, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [04001155](04001155/README.md) | Navajo Nation Council Chamber | Window Rock | `af6e2060-ad6f-455e-a284-1b7b76c407ee` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/3/3 = 3.60'}] |
| [83002997](83002997/README.md) | Isaacson Building | St. Johns | `54bfa077-d3fa-48ca-89a0-36e4cc966e6d` | held | HELD | [{'label': 'Final', 'scores': '4/4/3/3/2 = 3.20'}] |
| [87001421](87001421/README.md) | Painted Desert Inn | Petrified Forest National Park | `58e6c79d-ed3f-4d21-a3bf-ac99801031e8` | held | HELD | [{'label': 'Final', 'scores': '3/3/4/3/3 = 3.20'}] |
| [92000686](92000686/README.md) | Butterfly Lodge | Greer | `a9175eb2-4985-4d6c-840f-811d20ae8c9c` | held | HELD | [{'label': 'Final', 'scores': '4/4/3/3/3 = 3.40'}] |
| [93000624](93000624/README.md) | Eagar School | Eagar | `be506d68-8057-4e4c-bbf8-76f5aa9ba598` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/3/2 = 3.00'}] |
| [97000369](97000369/README.md) | Alpine Elementary School | Alpine | `c81cf08b-134b-4079-9556-a991877459d3` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/2 = 3.00'}] |

## Census refs without a sculpt script yet

- 01000792 Rattlesnake Point Pueblo — status unmatched, held: site: tier S, never forced into a building footprint
- 05000284 Painted Desert Community Complex — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 07000506 Chinle Franciscan Mission Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 09000082 Sage Memorial Hospital School of Nursing, Ganado Mission — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000167 Hubbell Trading Post National Historic Site — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 70000066 Canyon de Chelly National Monument — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 75000217 Painted Desert Inn — status queued, held: duplicate listing of 87001421 Painted Desert Inn, same GERS 58e6c79d-ed3f-4d21-a3bf-ac99801031e8 modelled once under NHL ref
- 75000335 St. Michael's Mission — status unmatched, held: top candidate is later cross-plan church, wrong building; no candidate matches 27x60ft mission house
- 77000129 Thirty-Fifth Parallel Route — status unmatched, held: site: tier S, never forced into a building footprint
- 86002854 Los Burros Ranger Station — status unmatched, held: zero candidates in Overture match data
- 87002451 PS Knoll Lookout Complex — status unmatched, held: structure: tier S, never forced into a building footprint
- 87002453 Lake Mountain Lookout Complex — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001617 Allentown Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001618 Sanders Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 88001623 Querino Canyon Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 93000511 Water Canyon Administrative Site — status unmatched, held: 4-building complex, all candidates score 0 nearest 48.9m shed
- 93000625 Eagar Townsite Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 93000626 Colter Ranch Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
