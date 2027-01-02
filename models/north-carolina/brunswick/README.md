# Brunswick County, North-Carolina — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-carolina-brunswick-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census refs: 17 · index entries: 17 · sculpt scripts: 2 · canonical packaged scripts/models: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 15
- Index counts: `{"entries": 17, "finished": 1, "held": 1, "queued": 0, "unmatched": 15, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [75001242](75001242/README.md) | Bald Head Island Lighthouse | Southport | `9c31cdc9-58bf-4042-be85-82062af40bc9` | finished | PASS | [{'label': 'Final', 'scores': '4.0/3.5/3.5/3.5/4.0 = 3.7'}] |
| [79001663](79001663/README.md) | Brunswick County Courthouse | Southport | `1a79e16f-68a5-4fc1-9d3e-e812118491e9` | held | HELD | 3.3 |

## Census refs without a sculpt script yet

- 00001553 Oak Island Life Saving Station — status unmatched, held: No Overture candidate near point; extant 1889 life-saving station at 217 Caswell Beach Rd, footprint missing/rematch needed
- 07000293 Oak Island Lighthouse — status unmatched, held: structure: tier S, never forced into a building footprint
- 100006808 John N. Smith Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 100012432 Winnabow — status unmatched, held: All candidates >117 m away score 0; extant c.1845 house at 677 Governor Road SE, no defensible footprint
- 11000888 New Hope Presbyterian Church — status unmatched, held: Candidates 107/111 m away score 0; extant 1895 church, no defensible footprint near point
- 13000698 Orton Plantation (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 13001025 Fort Caswell Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 70000442 St. Philip's Church Ruins — status unmatched, held: St. Philip Church ruins; nearest candidates 63-147 m score 0 incl. visitors center, no defensible footprint for ruins
- 73001294 Orton Plantation — status unmatched, held: No Overture candidate near point; Orton Plantation main house extant, footprint missing/rematch needed (district ref 13000698 is census-only)
- 74001327 Fort Johnston — status unmatched, held: site: tier S, never forced into a building footprint
- 78001931 Cape Fear Lighthouse Complex — status unmatched, held: Cape Fear Lighthouse tower demolished 1958; surviving keepers cottages have no candidate footprint near point
- 78001932 Brunswick Town Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80002801 Southport Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94000532 T. B. McCLINTIC — status unmatched, held: structure: tier S, never forced into a building footprint
- 97001496 Bald Head Creek Boathouse — status unmatched, held: All candidates 119-139 m away score 0; Bald Head Creek Boathouse extant in marsh, no defensible footprint
