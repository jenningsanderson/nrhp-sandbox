# Jefferson County, West Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-jefferson-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 87 · sculpt scripts: 0 · census refs without sculpt: 87
- Index counts: `{"entries": 87, "finished": 0, "held": 0, "queued": 21, "unmatched": 66, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 00000254 Woodlawn — status unmatched, held: no defensible footprint: nearest candidate 432.8m score 0.0
- 00001308 Charles Town, Old, Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 01000779 Charles Town Mining, Manufacturing, and Improvement Company Building — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 01001189 St. George's Chapel — status unmatched, held: no defensible footprint: nearest candidate 36.0m score 4.0
- 03000346 Allemong, Christian, House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 04000912 Halltown Colored Free School — status unmatched, held: no defensible footprint: nearest candidate 23.9m score 16.1
- 06000165 Elmwood-on-the-Opequon — status unmatched, held: no candidate footprint within 300m of NRHP point
- 06000654 York Hill — status unmatched, held: no candidate footprint within 300m of NRHP point
- 07000239 Cool Spring Farm — status unmatched, held: no defensible footprint: nearest candidate 253.8m score 30.0
- 07000241 Barleywood — status unmatched, held: no candidate footprint within 300m of NRHP point
- 07000780 Duffields Depot — status unmatched, held: no defensible footprint: nearest candidate 15.5m score 24.5
- 07001416 Rock Spring — status unmatched, held: no candidate footprint within 300m of NRHP point
- 09000733 South Charles Town Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100000572 Feagans' Mill Complex — status unmatched, held: no defensible footprint: nearest candidate 28.6m score 11.4
- 10000170 Beverley Boundary Increase — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100006390 Taylor’s Meadow — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100006504 Spring Grove — status unmatched, held: no candidate footprint within 300m of NRHP point
- 100008071 Haines, Nathan, Farm — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 100008072 Weirick and Weller Waterwheel — status unmatched, held: structure: tier S, never forced into a building footprint
- 100008820 Osbourn, James, Farm — status unmatched, held: site: tier S, never forced into a building footprint
- 100009140 Haines, Nathan, Farm (Boundary Increase) — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 100010180 Rees-Daniel Farm — status unmatched, held: no defensible footprint: nearest candidate 69.3m score 30.0
- 100010589 Woodbyrne — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100011003 Isaac Clymer Farm — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100011745 Houser-Mahoney House — status unmatched, held: no candidate footprint within 300m of NRHP point
- 13001166 Potomac Mills — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000041 Harpers Ferry National Historical Park — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 71000882 Shepherd's Mill — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 72001288 Traveller's Rest — status unmatched, held: no candidate footprint within 300m of NRHP point
- 73001908 Claymont Court — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 73001909 Harewood — status unmatched, held: no defensible footprint: nearest candidate 401.5m score 0.0
- 73001910 Jefferson County Courthouse — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 73001911 Richwood Hall — status unmatched, held: no defensible footprint: nearest candidate 422.0m score 0.0
- 73001912 Washington, Charles, House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 73001913 Worthington, Robert, House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 73001914 Beall-Air — status unmatched, held: no defensible footprint: nearest candidate 19.5m score 20.5
- 73001915 St. Peter's Roman Catholic Church — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 73001916 Prato Rio — status unmatched, held: no defensible footprint: nearest candidate 11.1m score 28.9
- 73001917 Cold Spring — status unmatched, held: no defensible footprint: nearest candidate 372.8m score 0.0
- 73001918 Elmwood — status unmatched, held: no defensible footprint: nearest candidate 458.6m score 0.0
- 73001919 Rumsey Hall — status unmatched, held: no defensible footprint: nearest candidate 261.2m score 16.7
- 73001920 Shepherdstown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74002004 Cedar Lawn — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 74002005 Woodbury — status unmatched, held: no defensible footprint: nearest candidate 22.5m score 17.5
- 76001938 Hazelfield — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 78002798 New Opera House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 79002583 White House Farm — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 79002584 Harpers Ferry Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80004024 Aspen Hill — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 80004025 Middleway Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82004319 Blakeley — status unmatched, held: no defensible footprint: nearest candidate 535.8m score 0.0
- 82004320 Rion Hall — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 82004321 Bower, The — status unmatched, held: no defensible footprint: nearest candidate 15.3m score 24.7
- 82004322 Burr, Peter, House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 82004323 Lucas, Capt. William and Lucas, Robert, House — status unmatched, held: no defensible footprint: nearest candidate 566.9m score 0.0
- 83003238 Gibson--Todd House — status unmatched, held: no defensible footprint: nearest candidate 23.6m score 16.4
- 83003239 Morgan--Bedinger--Dandridge House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 83003241 Van Swearingen-Shepherd House — status unmatched, held: no defensible footprint: nearest candidate 217.6m score 25.0
- 84003588 Belvedere — status unmatched, held: no candidate footprint within 300m of NRHP point
- 84003591 Halltown Union Colored Sunday School — status unmatched, held: no defensible footprint: nearest candidate 13.5m score 26.5
- 84003594 Jacks-Manning Farm — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 85000767 Allstadt House and Ordinary — status unmatched, held: no defensible footprint: nearest candidate 82.6m score 13.8
- 85002471 Lee-Longsworth House — status unmatched, held: no defensible footprint: nearest candidate 14.1m score 25.9
- 85003521 Hillside — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 87000486 Beverley — status unmatched, held: no defensible footprint: nearest candidate 13.3m score 26.7
- 87001205 Shepherdstown Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87002524 Strider Farm — status unmatched, held: no defensible footprint: nearest candidate 10.8m score 29.2
- 88001588 Fruit Hill — status unmatched, held: no defensible footprint: nearest candidate 10.7m score 29.3
- 88001596 Marshall, James, House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 88002668 Glenburnie — status unmatched, held: no defensible footprint: nearest candidate 9.3m score 30.7
- 88002670 Falling Spring--Morgan's Grove — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 89002316 Rockland — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 90000716 Rose Hill Farm — status unmatched, held: no defensible footprint: nearest candidate 13.8m score 26.2
- 91001735 Grubb, William, Farm — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 93000616 Media Farm — status unmatched, held: no defensible footprint: nearest candidate 32.6m score 7.4
- 93001444 The Hermitage — status unmatched, held: no defensible footprint: nearest candidate 18.2m score 21.8
- 94000214 Hopewell — status unmatched, held: no defensible footprint: nearest candidate 444.6m score 0.0
- 94001286 Tackley Farm — status unmatched, held: no defensible footprint: nearest candidate 582.4m score 0.0
- 95000418 Jefferson County Alms House — status unmatched, held: no defensible footprint: nearest candidate 13.3m score 26.7
- 95001322 Altona — status unmatched, held: no candidate footprint within 300m of NRHP point
- 96001574 Gap View Farm — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97000263 Downtown Charles Town Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 98001074 Ripon Lodge (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 98001467 Rellim Farm — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 99000285 Sunnyside Farm — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 99000286 Morgan's Grove — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 99001397 Boidstones Place — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
