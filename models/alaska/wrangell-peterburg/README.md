# Wrangell-Peterburg County, Alaska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `alaska-wrangell-peterburg-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 10 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 7
- Index counts: `{"entries": 10, "finished": 0, "held": 3, "queued": 0, "unmatched": 7, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [70000918](70000918/README.md) | Chief Shakes Historic Site | Wrangell | `9891ced2-ff20-4d3d-892a-070df3155444` | held | HELD | 3.1 |
| [79003765](79003765/README.md) | Sons of Norway Hall | Petersburg | `473fb3d0-e5ba-4fe2-b1ca-c614fe731d39` | held | HELD | 2.9 |
| [87000654](87000654/README.md) | Saint Philip's Episcopal Church | Wrangell | `34b49708-5fd6-46c1-b190-9e6ab33dc48d` | held | HELD | 3.3 |

## Census refs without a sculpt script yet

- 04000416 Five Finger Light Station — status unmatched, held: district: census entry only (named 'Five Finger Lighthouse' candidate noted, not forced); contributing buildings not individually matched this run
- 04000658 JUDITH ANN (Riverboat) — status unmatched, held: structure (riverboat): tier S, never forced into a building footprint
- 04001568 Cape Decision Light Station — status unmatched, held: district: census entry only (named 'Cape Decision Light' candidate 90 m noted, not forced); contributing buildings not individually matched this run
- 05000285 F/V CHARLES W (Schooner) — status unmatched, held: structure (schooner): tier S, never forced into a building footprint
- 88001061 ETOLIN CANOE — status unmatched, held: site: tier S, never forced into a building footprint
- 91001937 CHUGACH (Ranger Boat) — status unmatched, held: structure (ranger boat): tier S, never forced into a building footprint
- 97001677 Kake Cannery — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
