# Onslow County, North-Carolina — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-carolina-onslow-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census refs: 15 · index entries: 15 · sculpt scripts: 2 · canonical packaged scripts/models: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 13
- Index counts: `{"entries": 15, "finished": 1, "held": 1, "queued": 0, "unmatched": 13, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [89000166](89000166/README.md) | Mattocks, William Edward, House | Swansboro | `4d4261f2-4a4b-4f9b-b283-ee3b51061137` | finished | PASS | 3.6 |
| [99000868](99000868/README.md) | Yopps Meeting House | Sneads Ferry | `e645a422-d2c5-417a-ad5c-cc967ed60523` | held | PASS | 3.6 |

## Census refs without a sculpt script yet

- 79003338 Palo Alto Plantation — status unmatched, held: no defensible footprint: nearest candidate 120.5m score 0.0
- 86003504 Venters Farm Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 89001850 Bank of Onslow and Jacksonville Masonic Temple — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 89001851 Futral Family Farm — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 89001852 Pelletier House and Wantland Spring — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 89001853 Catherine Lake Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 89001854 Southwest Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 89002349 Alum Spring — status unmatched, held: site: tier S, never forced into a building footprint
- 90000439 Mill Avenue Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 90000440 Swansboro Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 90000441 Richlands Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 91000465 Avirett--Stephens Plantation — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 99000063 Taylor Farm — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
