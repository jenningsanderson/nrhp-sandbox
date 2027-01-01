# Marshall County, West-Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-marshall-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 12 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 11
- Index counts: `{"entries": 12, "finished": 1, "held": 0, "queued": 0, "unmatched": 11, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [86003678](86003678/README.md) | Ferrell-Holt House | Moundsville | `6fa89685-956a-4d40-9bce-9a6e479ec30e` | finished | PASS | [{'label': 'Final', 'scores': '4.0/3.5/3.5/4.0/3.0 = 3.60'}] |

## Census refs without a sculpt script yet

- 02001521 Cockayne, Bennett, House — status unmatched, held: no defensible footprint: nearest candidate 6.6m score 33.4
- 100002852 Prabhupada's Palace of Gold — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100012202 West Virginia-Pennsylvania Sinclair Cornerstone — status unmatched, held: object: tier S, never forced into a building footprint
- 12001051 Spencer Cemetery — status unmatched, held: object: tier S, never forced into a building footprint
- 66000751 Grave Creek Mound — status unmatched, held: structure: tier S, never forced into a building footprint
- 92001485 McMechen Lockmaster Houses on the Ohio River — status unmatched, held: no defensible footprint: nearest candidate 26.4m score 13.6
- 93000612 Cameron City Pool--PWA Project 1196 — status unmatched, held: no defensible footprint: nearest candidate 501.7m score 0.0
- 95000252 Moundsville Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 95001326 Price, Bushrod Washington, House — status unmatched, held: no defensible footprint: nearest candidate 29.9m score 30.1
- 96000987 West Virginia State Penitentiary — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 98001473 Cameron Downtown — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
