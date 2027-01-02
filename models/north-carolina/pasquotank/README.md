# Pasquotank County, North Carolina — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-carolina-pasquotank-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 15 · sculpt scripts: 0 · packages built: 0 · package failures: 0 · census refs without sculpt: 15
- Index counts: `{"entries": 15, "finished": 0, "held": 0, "queued": 5, "unmatched": 10, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 100006461 Elizabeth City Industrial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100010666 Elizabeth City Cotton Mills — status queued, held: queued rematch: NRHP point ~400m from published coords, mill complex not represented
- 100012090 Oak Grove Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 72000983 Old Brick House — status queued, held: queued rematch: nearest 86.1m oversized for 1.5-story house
- 72000984 Morgan House — status queued, held: queued rematch: no candidates, published coords ~340m west of NRHP point
- 77001007 Elizabeth City Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83001901 Newland Road Site — status unmatched, held: site: tier S, never forced into a building footprint
- 94000080 Norfolk Southern Passenger Station — status queued, held: queued rematch: two near-tied candidates neither matches documented 98x36ft station; ambiguous identity
- 94000081 Northside Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94000082 Elizabeth City Water Plant — status queued, held: queued rematch: no candidates, published coords ~360m south of NRHP point
- 94000083 Elizabeth City State Teachers College Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94000163 Elizabeth City Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94000164 Shepard Street--South Road Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94000165 Riverside Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94000386 Episcopal Cemetery — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
