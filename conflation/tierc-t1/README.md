# NRHP Montana Tier C churn tranche 1 — Flathead + Glacier 2026-12-28

20 targets (17 Flathead incl 99000778 tier X, 86003692/86000365 tier N; 3 Glacier).
Phase 1: per-target NRHP point +1 km envelopes, latest Overture via
stac.overturemaps.org = 2026-12-16.0, buildings/addresses/places range-read
(phase1.py/json/log; supplement.py/json/log lists all buildings for refs whose
chosen/rejected candidates fall outside nearest-12). Already-claimed GERS
excluded (809 claimed at run start). Never Overpass.
Queue-lon correction: 86003692/86000365 queue lon -108.x is a UTM zone mislabel
(nomination UTM eastings 711080/705420 are zone-11; Logging/Bowman Lake are west
of -114). Envelopes used corrected -114.130,48.741 / -114.202,48.831; both
named footprints found (Patrol Cabin 6.3 m + Boat House 18.2 m; Bowman Ranger
Station 42.6 m), confirming correction. usedLonLat/queueLonLat in index metadata.
Nomination Text+Photos cache-first sequential 2 s in cache/ (40 PDFs, no 429);
text read, photo contact sheets viewed (pages/*-sheet.jpg). Not digitized:
100008041 Text+Photos; Photos only 88001094, 08000334, 08000335 (labeled).
Bespoke pipeline/manual/<ref>.py rooted in chosen footprint
(_tierc_t1_builder.py from batch-C builder), renders x3 in
pipeline/manual-review/ (local, not push), same-agent critical judge
(depth 2/2, NOT independent) scoring massing/openings/features/materials/
footprintFit in index + <ref>-REVIEW.md. footprintFit <2.5 would demote held;
none sculpted below 2.5 (Wurtz exactly 2.5, named identity).
Only flathead/glacier index.yaml updated (+models-by-gers, manual scripts,
REVIEW.md). No manifest/site/other counties touched. No push.

## Finished (10)
Flathead: 88001096 Walsh Guest Lodge f471e45e; 08001014 Coffee Shop bf02f8f7
(named Jammer Joe's, reassigned past lodge cabins); 96000661 Wurtz b20d158f
(named Wurtz Cabin, fit 2.5); 99000777 Coal Creek 7a662e87; 86000353 Loneman
be274243; 86003701 Lower Park Creek d214497b; 86003692 Lower Logging Lake
d2339c96; 86000365 Bowman Lake 336e7434.
Glacier: 08000334 Logan Pass d34187a3; 08000335 Saint Mary 46612973
(entrance/checking stations separate, not modeled).

## Held unmatched, no model (10)
98001527 Wheeler (nearest 427 m, unnamed cabin cluster, no convergence);
100008041 Ford Schoolhouse (address point, no footprint; Ford Cabin different;
nomination not digitized); 98001365 Walsh Lodge (no building within 1 km);
88001092 Miller, 88001099 Raftery, 88001094 Schoenberger (0 buildings in 1 km;
Raftery/Schoenberger share identical queue point); 88001098 Walsh Homestead
(nearest 731 m = Guest Lodge cluster); 86000342 Ford Creek (place point 75 m,
0 buildings); 99000778 Cattle Queen (0 buildings); 99000776 Sun Camp (0 buildings).

## Counts after
Flathead entries 116, finished 105, held 11, queued 0, publishableRefs 107.
Glacier entries 17, finished 15, held 2, queued 0, publishableRefs 15.
Validated: YAML parses, no duplicate refs in either county, all finished
model paths exist with matching bytes/sha256.
