# Humboldt County, Nevada — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `nevada-humboldt-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 13 · sculpt scripts: 7 · packages built: 7 · package failures: 0 · census refs without sculpt: 6
- Index counts: `{"entries": 13, "finished": 3, "held": 4, "queued": 0, "unmatched": 6, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03001067](03001067/README.md) | Martin Hotel | Winnemucca | `5b86fbe4-b66b-4416-bd42-27447b63c8fe` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3/3.5/4/4 = 3.60'}] |
| [05000471](05000471/README.md) | Winnemucca Hotel | Winnemucca | `7020e601-3eac-48c5-b0c5-45497f540c89` | held | HELD | [{'label': 'Final', 'scores': '3/3.5/2.5/3/2 = 2.80'}, {'label': 'Re-Judge', 'scores': '2.5/3/3/3/2 = 2.70'}] |
| [75001112](75001112/README.md) | Micca House | Paradise Valley | `461aba54-0c5f-412c-8260-99c47aa5ef02` | finished | PASS | [{'label': 'Final', 'scores': '4/3.5/3.5/3.5/3 = 3.50'}] |
| [80002467](80002467/README.md) | Record, W. C., House | Winnemucca | `dc428d15-d39a-49fe-9fc9-6389d0d765bf` | held | HELD | [{'label': 'Final', 'scores': '3/2.5/3/3.5/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3/3.5/3 = 3.30'}] |
| [90000137](90000137/README.md) | US Post Office--Winnemucca Main | Winnemucca | `2f0a13a4-1f4d-4d02-a1aa-2d51d1cb45c2` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3.5/4/4.5 = 4.00'}] |
| [91001651](91001651/README.md) | Golconda School | Golconda | `9ee3248b-79a0-4452-95cb-c8b8a05b9c36` | held | HELD | [{'label': 'Final', 'scores': '4/3.5/4/4/2.5 = 3.60'}, {'label': 'Re-Judge', 'scores': '4/4/4/4/2.5 = 3.70'}] |
| [91001654](91001654/README.md) | Winnemucca Grammar School | Winnemucca | `274c444f-4a4d-4b7a-9d4b-b70a987c4b6b` | held | HELD | [{'label': 'Final', 'scores': '3.5/3/3/4/2.5 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/3.5/3.5/4/2.5 = 3.30'}] |

## Census refs without a sculpt script yet

- 76001142 Silver State Flour Mill — status unmatched, held: all candidates 351m+ away, none convergent with mill/warehouse
- 78001722 Applegate-Lassen Trail — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83001109 Humboldt County Courthouse — status unmatched, held: only house-scale candidates near point; courthouse footprint missing in Overture 2026-12-16.0
- 95000322 Humboldt River Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 95000329 Andorno Station — status unmatched, held: candidates 93-375m, none convergent
- 96000662 Paradise Valley Ranger Station — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
