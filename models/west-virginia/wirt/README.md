# Wirt County, West-Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-wirt-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 6, "finished": 1, "held": 2, "queued": 0, "unmatched": 3, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [04000918](04000918/README.md) | Wirt County Courthouse | Elizabeth | `79e0327a-17b7-4c16-a627-16f7762ff19c` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.0/3.0/3.5/3.5 = 3.30'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.0/3.5 = 3.40'}] |
| [74002021](74002021/README.md) | Beauchamp-Newman House | Elizabeth | `25f68d13-0e4f-4816-b8b2-d422882655a4` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.0/2.5/3.0/3.0 = 2.90'}, {'label': 'Final', 'scores': '3.5/3.5/3.0/3.5/3.0 = 3.30'}] |
| [86003232](86003232/README.md) | Kanawha Hotel | Elizabeth | `8b4b1ba7-916b-4c69-84d2-0c7f99bd3286` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.0/3.0/3.5/3.5 = 3.20'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |

## Census refs without a sculpt script yet

- 71000884 Burning Springs Complex — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82004332 Ruble Church — status unmatched, held: no defensible footprint: nearest candidate 13.7m score 26.3
- 89001781 Buffalo Church — status unmatched, held: no candidate footprint within 300m of NRHP point
