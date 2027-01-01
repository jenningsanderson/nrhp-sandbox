# Crisp County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-crisp-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 4 · sculpt scripts: 1 · packages built: 1 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 4, "finished": 1, "held": 0, "queued": 0, "unmatched": 3, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [84000977](84000977/README.md) | US Post Office--Cordele | Cordele | `d9583590-37c9-49fa-98bf-1d97be3b1958` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3.5/3.5/3.5/4 = 3.6'}] |

## Census refs without a sculpt script yet

- 04000339 O'Neal School Neighborhood Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 89000803 Cordele Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97000336 Gillespie--Selden Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
