# Kanawha County, West Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-kanawha-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 91 · sculpt scripts: 0 · census refs without sculpt: 91
- Index counts: `{"entries": 91, "finished": 0, "held": 0, "queued": 42, "unmatched": 49, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 00000252 Charleston Baptist Temple — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 00001315 St. Albans Main Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 01001329 Sterrett Brothers' Dry Goods Store — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 02000253 Smith--Giltinan House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 02000885 Maple Terrace Court and Walton Apartments — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 04000309 Weimer, James, House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 06000166 Downtown Charleston Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 07000782 McClung's Price Place — status unmatched, held: no candidate footprint within 300m of NRHP point
- 08000392 Elk City Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100004950 West Virginia Schools for the Colored Deaf & Blind — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 100005412 St. Albans Railroad Industry Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100005828 Charmco Building — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 100006395 West Virginia State University Faculty House Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100007165 Five Corners Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100008821 Tiskelwah School — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 100011004 Beni Kedem Shrine Temple — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 100011005 Kanawha & Michigan Railway Depot Warehouse — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 100012201 Carter G. Woodson School — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 12000181 Luna Park Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 14001060 East End Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 15000841 Summers House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 70000654 Dutch Hollow Wine Cellars — status unmatched, held: structure: tier S, never forced into a building footprint
- 70000655 South Charleston Mound — status unmatched, held: structure: tier S, never forced into a building footprint
- 74002006 Little Brick Church — status unmatched, held: no defensible footprint: nearest candidate 13.9m score 26.1
- 74002007 Holly Grove Mansion — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 74002008 Sunrise — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 74002009 West Virginia Capitol Complex — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74002010 African Zion Baptist Church — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 74002011 Ebenezer Chapel — status unmatched, held: no defensible footprint: nearest candidate 11.2m score 28.8
- 75001893 Cedar Grove — status unmatched, held: no defensible footprint: nearest candidate 23.8m score 16.2
- 75001894 Craik-Patton House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 77001376 Chilton House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 77001377 St. Mark's Episcopal Church — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 78002799 Shrewsbury, Samuel, Sr., House — status unmatched, held: no defensible footprint: nearest candidate 8.9m score 31.1
- 78002800 East End Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78002801 Kanawha County Courthouse — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 78002802 Laidley-Summers-Quarrier House — status unmatched, held: no defensible footprint: nearest candidate 12.8m score 27.2
- 78002803 Harriman, John, House — status unmatched, held: no defensible footprint: nearest candidate 25.8m score 14.2
- 79002585 MacFarland House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 79002586 Beeches, The — status unmatched, held: no defensible footprint: nearest candidate 16.6m score 23.4
- 80004026 Kearse Theater — status unmatched, held: no defensible footprint: nearest candidate 20.9m score 19.1
- 80004027 Wood, Col. Henry Hewitt, House — status unmatched, held: no defensible footprint: nearest candidate 6.8m score 33.2
- 80004028 Malden Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82004324 Breezemont — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 82004325 Littlepage Stone Mansion — status unmatched, held: no defensible footprint: nearest candidate 13.9m score 26.1
- 83003242 Mohler, William E., House — status unmatched, held: no defensible footprint: nearest candidate 188.1m score 25.0
- 84000390 Barnes-Wellford House — status unmatched, held: no defensible footprint: nearest candidate 9.9m score 30.1
- 84000393 Bird Haven — status unmatched, held: no defensible footprint: nearest candidate 8.9m score 31.1
- 84000395 Bougemont Complex — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 84000396 Briarwood — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 84000397 Chilton, W. E. II, House — status unmatched, held: no defensible footprint: nearest candidate 11.8m score 28.2
- 84000399 Cox-Morton House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 84000400 Cox-Parks House — status unmatched, held: no defensible footprint: nearest candidate 14.4m score 25.6
- 84000401 Crawford-Gardner House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 84000404 Dalgain — status unmatched, held: no defensible footprint: nearest candidate 6.7m score 33.3
- 84000405 Danner-Fletcher House — status unmatched, held: no defensible footprint: nearest candidate 12.3m score 27.7
- 84000407 Gilliland, William S., Log Cabin and Cemetery — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 84000409 McAndrews-Gallaher House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 84000411 Stoneleigh — status unmatched, held: no defensible footprint: nearest candidate 10.6m score 29.4
- 84000413 Thomas-McJunkin-Love House — status unmatched, held: no defensible footprint: nearest candidate 11.2m score 28.8
- 84000782 Chesapeake and Ohio Depot — status unmatched, held: no defensible footprint: nearest candidate 13.2m score 26.8
- 84003602 Daniel Boone Hotel — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 84003607 Grosscup Road Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84003611 Hansford, Felix G., House — status unmatched, held: no defensible footprint: nearest candidate 436.1m score 0.0
- 84003615 Pratt Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85003360 Spring Hill Cemetery Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85003408 Plaza Theatre — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 85003475 Loewenstein and Sons Hardware Building — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 87002518 Bank of St. Albans Building — status unmatched, held: no defensible footprint: nearest candidate 9.2m score 30.8
- 87002526 Starks, Samuel, House — status unmatched, held: no defensible footprint: nearest candidate 31.9m score 8.1
- 88000639 Charleston City Hall — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 88001462 Gilmore, Elizabeth Harden, House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 88001585 East Hall — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 88001587 Canty House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 89001782 St. John's Episcopal Church — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 89001800 Edgewood Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 90000712 Good Shepherd Church — status unmatched, held: no defensible footprint: nearest candidate 14.7m score 25.3
- 90000713 Edwards William H. & William S., House — status unmatched, held: no defensible footprint: nearest candidate 440.2m score 0.0
- 90001068 Garnet High School — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 91000446 Young--Noyes House — status unmatched, held: no defensible footprint: nearest candidate 25.4m score 14.6
- 91001011 Simpson Memorial Methodist Episcopal Church — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 92000303 Lee, Mattie V., Home — status unmatched, held: no defensible footprint: nearest candidate 10.3m score 29.7
- 93000228 Kanawha State Forest Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 94000720 United Carbon Building — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 94001285 St. Albans Post Office — status unmatched, held: no defensible footprint: nearest candidate 10.6m score 29.4
- 96000439 Woodrums' Building — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 96000442 Clendenin Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97000785 St. Albans Chesapeake and Ohio Railroad Depot — status unmatched, held: no defensible footprint: nearest candidate 18.3m score 21.7
- 98000285 St. Paul Baptist Church — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 99001398 Charleston Municipal Auditorium — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 99001399 Washington, Booker T., High School — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
