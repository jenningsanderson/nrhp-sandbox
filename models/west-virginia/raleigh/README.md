# Raleigh County, West-Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-raleigh-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 10 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 8
- Index counts: `{"entries": 10, "finished": 1, "held": 1, "queued": 0, "unmatched": 8, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00001309](00001309/README.md) | Beckley Feed and Hardware Company | Beckley | `8d119a06-c524-4707-a250-43ddde30acd7` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.5/2.5/2.5/2.0 = 2.40'}, {'label': 'Final', 'scores': '3.0/3.5/3.0/3.5/2.0 = 3.00'}] |
| [70000665](70000665/README.md) | Wildwood | Beckley | `7d7bb783-e377-45a4-9ec4-58ef0319ce28` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.0/3.5/3.0 = 3.30'}, {'label': 'Final', 'scores': '4.0/3.5/3.5/3.5/3.0 = 3.50'}] |

## Census refs without a sculpt script yet

- 06000163 Sophia Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100000947 Beckley Mill Site — status unmatched, held: site: tier S, never forced into a building footprint
- 100008836 New Salem Baptist Church — status unmatched, held: no defensible footprint: nearest candidate 252.0m score 0.0
- 100010187 Wright-Hunter Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 84003658 St. Colman's Roman Catholic Church and Cemetery — status unmatched, held: no defensible footprint: nearest candidate 402.3m score 0.0
- 90001640 Trump--Lilly Farmstead — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94000722 Beckley Courthouse Square Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 98000287 Little Beaver Dam — status unmatched, held: structure: tier S, never forced into a building footprint
