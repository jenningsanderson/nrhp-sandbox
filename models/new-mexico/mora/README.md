# Mora County, New-Mexico — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-mexico-mora-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 14 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 9
- Index counts: `{"entries": 14, "finished": 2, "held": 3, "queued": 0, "unmatched": 9, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [78001818](78001818/README.md) | Cassidy Mill | Cleveland | `5b6d79cc-fb2f-44ec-bb85-d9574eefa6bb` | finished | PASS | [{'label': 'Final', 'scores': '2.5/2.5/2/3/3.5 = 2.70'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3/3.5 = 3.30'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/4/3.5/3.5 = 3.60'}] |
| [79001541](79001541/README.md) | Cassidy, Daniel, and Sons General Merchandise Store | Cleveland | `37d9e2f0-9236-46a0-acb6-7867c0a43b31` | held | HELD | [{'label': 'Final', 'scores': '2/2/2/3/2 = 2.20'}, {'label': 'Re-Judge', 'scores': '2.5/2/2.5/3/2 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/3.5/3.5/3.5/2 = 3.10'}] |
| [79001542](79001542/README.md) | Strong, J. P., Store | Ocate | `cec26e87-0d14-4be1-9210-2789b1858858` | finished | PASS | [{'label': 'Final', 'scores': '3/3/2.5/2.5/4 = 3.00'}, {'label': 'Re-Judge', 'scores': '3.5/3/3/3.5/4 = 3.40'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/4 = 3.60'}] |
| [80004484](80004484/README.md) | Valdez, Narciso, House | Ocate | `f9675eeb-f70d-4a8b-ab31-19185d8cdcc1` | held | HELD | [{'label': 'Final', 'scores': '2.5/3/2.5/3/2.5 = 2.70'}, {'label': 'Re-Judge', 'scores': '3.5/3/3/3.5/2.5 = 3.10'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [91000602](91000602/README.md) | Santa Clara Hotel | Wagon Mound | `3e89b8e5-7221-478e-92af-8a3ab0c9afe3` | held | HELD | [{'label': 'Final', 'scores': '3/1.5/2.5/2.5/2.5 = 2.40'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |

## Census refs without a sculpt script yet

- 00001287 Tipton--Black Willow Ranch Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100001034 Guadalupita-Coyote Rural Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000044 Fort Union National Monument — status unmatched, held: site: tier S, never forced into a building footprint
- 66000478 Wagon Mound — status unmatched, held: site: tier S, never forced into a building footprint
- 66000480 Watrous — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 73001143 St. Vrain's Mill — status unmatched, held: site: tier S, never forced into a building footprint
- 73001144 La Cueva Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94000329 Ocate Creek Crossing and the Santa Fe Trail--Mora County Trail Segments — status unmatched, held: site: tier S, never forced into a building footprint
- 95000286 Valmora Sanatorium Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
