# Lander County, Nevada — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `nevada-lander-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 12 · sculpt scripts: 7 · packages built: 7 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 12, "finished": 5, "held": 2, "queued": 0, "unmatched": 5, "publishableRefs": 5}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03000750](03000750/README.md) | Lander County Courthouse | Austin | `f6ea89f7-adfb-43fa-a517-5fb71a7f819a` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/5 = 4.20'}] |
| [03000751](03000751/README.md) | Austin Methodist Church | Austin | `891e153b-2baa-415c-a3bb-42e693eeea77` | finished | PASS | [{'label': 'Final', 'scores': '3/4/3/4/3 = 3.40'}, {'label': 'Re-Judge', 'scores': '4/4/3/4/3 = 3.60'}] |
| [03000752](03000752/README.md) | Gridley Store | Austin | `692cb8d3-768d-4954-a06f-e37fa8c21dd0` | finished | PASS | [{'label': 'Final', 'scores': '4/4/4/4/4 = 4.00'}] |
| [03000754](03000754/README.md) | Austin City Hall | Austin | `98359306-57c5-49bd-90a0-9630c911022b` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/4/3/4/3 = 3.40'}] |
| [03000755](03000755/README.md) | St. George's Episcopal Church | Austin | `4f56fff0-6cd5-43b6-9a68-ba7c50ad949b` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/4 = 3.80'}] |
| [03000756](03000756/README.md) | Austin Masonic and Odd Fellows Hall | Austin | `ad94248a-0541-4178-bad6-1f997c4aa1df` | held | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
| [03000758](03000758/README.md) | St. Augustine's Catholic Church | Austin | `548a37a4-2382-42a1-bfed-03b38d67ef12` | finished | PASS | [{'label': 'Final', 'scores': '4/3/4/4/4 = 3.80'}] |

## Census refs without a sculpt script yet

- 00000821 Lander County High School — status unmatched, held: no defensible footprint: sole candidate is Stokes Castle 25.1m away, rejected; school+gymnasium absent from Overture candidates
- 03000753 Austin Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 03000757 Stokes Castle — status unmatched, held: site: tier S, never forced into a building footprint
- 03000759 Nevada Central Turntable — status unmatched, held: site: tier S, never forced into a building footprint
- 71000489 Austin Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
