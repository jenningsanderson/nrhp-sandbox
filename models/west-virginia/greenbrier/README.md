# Greenbrier County, West Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-greenbrier-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 47 · sculpt scripts: 0 · census refs without sculpt: 47
- Index counts: `{"entries": 47, "finished": 0, "held": 0, "queued": 14, "unmatched": 33, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 01001327 Oakhurst Links — status unmatched, held: site: tier S, never forced into a building footprint
- 04000307 Stone Manse — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 05000396 Ronceverte Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 05000397 Organ Cave — status unmatched, held: site: tier S, never forced into a building footprint
- 07001415 Homeplace — status unmatched, held: no defensible footprint: nearest candidate 6.8m score 33.2
- 08001236 Argabrite House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 100002851 New Deal Resources in Greenbrier State Forest Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100008074 Rupert School — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 100011010 Arbuckle's Fort — status unmatched, held: site: tier S, never forced into a building footprint
- 100011744 Chapel of the Immaculate Conception of the Blessed Virgin Mary — status unmatched, held: no candidate footprint within 300m of NRHP point
- 12001047 Edgefield — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 72001286 Old Stone Church — status unmatched, held: no defensible footprint: nearest candidate 94.2m score 28.1
- 72001287 Supreme Court Library Building — status unmatched, held: no defensible footprint: nearest candidate 8.1m score 31.9
- 73001900 Greenbrier County Courthouse and Lewis Spring — status unmatched, held: no defensible footprint: nearest candidate 6.9m score 33.1
- 73001901 Stuart Manor — status unmatched, held: no defensible footprint: nearest candidate 13.1m score 26.9
- 74001997 John Wesley Methodist Church — status unmatched, held: no defensible footprint: nearest candidate 13.0m score 27.0
- 74001998 North, John A., House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 74001999 Withrow, James, House — status unmatched, held: no defensible footprint: nearest candidate 25.6m score 14.4
- 74002000 Greenbrier, The — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 75001887 Elmhurst — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 75001888 Creigh, David S., House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 75001889 Hartland — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 75001890 Price, Gov. Samuel, House — status unmatched, held: no defensible footprint: nearest candidate 10.8m score 29.2
- 75001891 Tuckwiller Tavern — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 76001933 Arbuckle, Alexander W., I, House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 76001934 Mt. Tabor Baptist Church — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 77001374 Morlunda — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 78002794 Miller, Alexander McVeight, House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 78002795 Lewisburg Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79002576 Tuscawilla — status unmatched, held: no defensible footprint: nearest candidate 6.1m score 33.9
- 80004020 Mountain Home — status unmatched, held: no defensible footprint: nearest candidate 9.1m score 30.9
- 81000598 Herns Mill Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 81000599 Hokes Mill Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 87002528 South Church Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87002529 Maple Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87002535 Confederate Cemetery at Lewisburg — status unmatched, held: site: tier S, never forced into a building footprint
- 89002318 Wylie, James, House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 90001846 Elmhurst (Boundary Increase) — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 91001730 Alderson Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 92000304 Deitz Farm — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92001481 Blue Sulphur Springs Pavilion — status unmatched, held: structure: tier S, never forced into a building footprint
- 93001231 Alderson Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94000352 Blue Bend Forest Camp — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94000353 Hopkins Mountain Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 96000525 Renick Farm — status unmatched, held: no defensible footprint: nearest candidate 445.9m score 0.0
- 97001411 Meadow River Lumber Building — status unmatched, held: no defensible footprint: nearest candidate 12.1m score 27.9
- 99000288 Sam Black Church — status unmatched, held: no defensible footprint: nearest candidate 29.9m score 10.1
