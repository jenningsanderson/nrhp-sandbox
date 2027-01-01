# Lewis County, West-Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-lewis-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 14 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 11
- Index counts: `{"entries": 14, "finished": 3, "held": 0, "queued": 2, "unmatched": 9, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [72001289](72001289/README.md) | Jackson's Mill | Jackson Mill | `e215a9c2-790f-4059-a185-ce45bb5a76e2` | finished | PASS | [{'label': 'Final', 'scores': '4.0/3.5/3.5/4.0/3.0 = 3.60'}] |
| [78002804](78002804/README.md) | Bennett, Jonathan M., House | Weston | `83cc0fc0-b74e-49a2-a78e-b3208739d14d` | finished | PASS | [{'label': 'Final', 'scores': '2.5/3.0/3.0/3.5/3.5 = 3.10'}, {'label': 'Final', 'scores': '3.0/3.5/3.5/3.5/3.5 = 3.40'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [85001583](85001583/README.md) | St. Bernard Church and Cemetery | Camden | `c18b6796-bf93-49b6-bb38-a73f38c29f2e` | finished | PASS | [{'label': 'Final', 'scores': '3.5/4.0/3.5/4.0/2.5 = 3.50'}, {'label': 'Final', 'scores': '3.5/4.0/3.5/4.0/3.0 = 3.60'}] |

## Census refs without a sculpt script yet

- 02000252 Upper Glady School — status unmatched, held: no defensible footprint: nearest candidate 20.8m score 19.2
- 04001596 Weston Downtown Residential Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 04001598 Jackson's Mill State 4-H Camp Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 06000175 May--Kraus Farm — status unmatched, held: no candidate footprint within 300m of NRHP point
- 100005827 Gum Farmstead Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100012526 Arnold – Old Hill Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 78002805 Weston State Hospital — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 81000603 Walkersville Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 85002468 Weston Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87000218 Annamede — status unmatched, held: no candidate footprint within 300m of NRHP point
- 93000224 Weston Colored School — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
