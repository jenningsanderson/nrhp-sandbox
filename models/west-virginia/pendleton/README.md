# Pendleton County, West-Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-pendleton-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 13 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 9
- Index counts: `{"entries": 13, "finished": 2, "held": 2, "queued": 0, "unmatched": 9, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [76001944](76001944/README.md) | Old Judy Church | Petersburg | `d8bd5b8f-1626-4272-aaa5-0d55bb8ea18f` | held | HELD | [{'label': 'Final', 'scores': '3.0/4.0/3.5/3.5/2.5 = 3.30'}, {'label': 'Final', 'scores': '4.0/4.0/3.5/3.5/2.5 = 3.50'}] |
| [82004328](82004328/README.md) | McCoy House | Franklin | `daa570b5-660d-4ce9-91d9-5bd97e11b384` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.0/3.0/4.0 = 3.40'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/4.0 = 3.60'}] |
| [85001593](85001593/README.md) | Bowers House | Sugar Grove | `9d550990-56fa-45db-9764-00cfb4f4605a` | finished | PASS | [{'label': 'Final', 'scores': '3.0/3.0/3.0/3.5/3.5 = 3.20'}, {'label': 'Final', 'scores': '3.0/3.5/3.5/3.5/3.5 = 3.40'}, {'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/3.5 = 3.50'}] |
| [86000775](86000775/README.md) | Pendleton County Poor Farm | Upper Tract | `a6d31536-e2d3-4888-a39a-53313dfac053` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.0/3.0/3.5/2.5 = 3.10'}, {'label': 'Final', 'scores': '3.5/3.5/3.0/3.5/2.5 = 3.20'}] |

## Census refs without a sculpt script yet

- 00000250 Priest Mill — status unmatched, held: no defensible footprint: nearest candidate 114.7m score 25.0
- 04000915 Boggs Mill — status unmatched, held: no defensible footprint: nearest candidate 6.1m score 33.9
- 11000557 Pitsenbarger, Ananais, Farm — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85001595 Cunningham-Hevener House — status unmatched, held: no defensible footprint: nearest candidate 19.3m score 20.7
- 86000773 Franklin Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86000779 Old Probst Church — status unmatched, held: no defensible footprint: nearest candidate 160.7m score 0.0
- 86000780 McCoy Mill — status unmatched, held: no defensible footprint: nearest candidate 83.0m score 25.0
- 93000382 Sites Homestead — status unmatched, held: no defensible footprint: nearest candidate 36.7m score 28.3
- 95001323 Circleville School — status unmatched, held: no defensible footprint: nearest candidate 523.3m score 0.0
