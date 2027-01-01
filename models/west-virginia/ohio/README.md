# Ohio County, West Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-ohio-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 56 · sculpt scripts: 0 · census refs without sculpt: 56
- Index counts: `{"entries": 56, "finished": 0, "held": 0, "queued": 15, "unmatched": 41, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 02001530 Wheeling Warehouse Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 05000658 Woodridge — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 06000174 Lang--Hess House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 07001418 Mount Saint Joseph — status unmatched, held: no candidate footprint within 300m of NRHP point
- 07001419 North Wheeling Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100003668 South Wheeling Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100008380 Virginia Apartments — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 100008822 Dimmeydale Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100011807 Warwood Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 13000685 Mt. Woods Cemetery — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 15000096 Riverside Iron Works Office Building — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 70000660 West Virginia Independence Hall — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 70000661 Shepherd Hall — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 70000662 Wheeling Suspension Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 75001896 Center Wheeling Market — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 78002807 List, Henry K., House — status unmatched, held: no defensible footprint: nearest candidate 18.2m score 21.8
- 78002808 Mount de Chantal Visitation Academy — status unmatched, held: no defensible footprint: nearest candidate 436.5m score 0.0
- 79002594 Stewart, David, Farm — status unmatched, held: no defensible footprint: nearest candidate 10.3m score 29.7
- 79002595 Oglebay Mansion Museum — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 79002596 Wheeling Baltimore and Ohio Railroad Passenger Station — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 79002597 Wheeling Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80004036 Monroe Street East Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80004407 West Liberty Presbyterian Church — status unmatched, held: no candidate footprint within 300m of NRHP point
- 81000606 Elm Grove Stone Arch Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 83003248 Carter Farm — status unmatched, held: no defensible footprint: nearest candidate 9.8m score 30.2
- 83003251 McKinley, Johnson Camden, House — status unmatched, held: no defensible footprint: nearest candidate 15.6m score 24.4
- 84003651 Centre Market Square Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84003655 Chapline Street Row Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87000127 Centre Market Square Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88002667 Good, L. S., House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 88002693 North Wheeling Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 89000183 Franzheim, Harry C. and Jessie F., House — status unmatched, held: no defensible footprint: nearest candidate 20.0m score 20.0
- 90000711 Wheeling Country Club — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 90001067 Ogden, H. C., House — status unmatched, held: no defensible footprint: nearest candidate 397.8m score 0.0
- 91000551 Woods, Robert C., House — status unmatched, held: no defensible footprint: nearest candidate 32.9m score 32.1
- 91000552 Hazlett, Robert W., House — status unmatched, held: no defensible footprint: nearest candidate 91.7m score 25.0
- 91001013 McLure, John, House — status unmatched, held: no defensible footprint: nearest candidate 6.3m score 33.7
- 91001728 Edemar — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 91001732 Elm Hill — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92000320 Wheeling Island Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92000863 Beagle Hotel — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 92000864 Stone Tavern at Roney's Point — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 92000872 Feay Inn — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 92000873 National Road Mile Markers Nos. 8, 9, 10, 11, 13, 14 — status unmatched, held: object: tier S, never forced into a building footprint
- 92000874 National Road Corridor Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 93000222 Highland Park Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 93000223 Tiernan, William Miles, House — status unmatched, held: no defensible footprint: nearest candidate 15.7m score 24.3
- 93001229 Russell, Charles W., House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 95000875 Fischer--Lasch Farmhouse — status unmatched, held: no defensible footprint: nearest candidate 24.5m score 15.5
- 96000440 Warwood Fire Station — status unmatched, held: no defensible footprint: nearest candidate 8.6m score 31.4
- 96000445 Woodsdale--Edgewood Neighborhood Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 96001528 Shaw Hall, West Liberty State College — status unmatched, held: no candidate footprint within 300m of NRHP point
- 96001529 Shotwell Hall, West Liberty State College — status unmatched, held: no defensible footprint: nearest candidate 414.2m score 0.0
- 96001572 Cathedral Parish School — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 97001415 La Belle Iron Works — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 99001402 East Wheeling Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
