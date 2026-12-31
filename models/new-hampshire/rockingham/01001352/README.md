---
nrhp_ref: 262890
name: St. Andrew's By-The-Sea
state: new-hampshire
county: rockingham
city: Rye
address: Church Rd., 0.2 mi. SE of jct. with South Rd. and Rte. 1A
gers_id: d36e17bf-aac1-4784-af43-5cf0c87994d8
overture_version: 2
status: finished
lon: -70.76638545
lat: 42.974090225
eave_height_m: 5.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001352.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001352.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001352
sculpt: sculpt.py
anchor:
  lon: -70.76638545
  lat: 42.974090225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005ae14c020ab151c0d0903bb6af7c4540bd80a8450eb151c09f628b93b17c4540f20698f90eb151c0cb918433ae7c45404e78ae940ab151c0a8efeb76ac7c45405ae14c020ab151c0d0903bb6af7c4540
  bbox:
  - -70.766539
  - 42.9740132
  - -70.7662359
  - 42.9741692
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01001352 — St. Andrew's By-The-Sea

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence

1876 St Andrew's By-The-Sea: random-rubble stone walls, brick quoining/surrounds, slate roof projecting eaves exposed rafter tails, sanctuary west larger + chancel east slightly shorter/narrower, west gable to Church Rd with large round Tiffany window, open belfry pyramidal slate roof on west ridge with weathervane, Celtic cross east ridge, main entrance SW south elevation paired doors in quoined brick arch under gable porch on chamfered posts with king-post truss/cross, south sanctuary 3 arched stained windows, chancel south rear door, east 3 narrow round-arch windows center taller, north 5 arched bays, exterior stone chimney near rear north. Photos viewed.

## Match decision

Identity: confident. Top d36e17bf score55.2 dist9.2m area256.5 name 'St Andrews by the Sea' class chapel - confident. Rejected 163603e8 small ML block north (parish/auxiliary).
Chosen GERS `d36e17bf-aac1-4784-af43-5cf0c87994d8` v2, score 55.2, dist 9.2 m,
area 256.5 m². Anchor = footprint ring vertex-mean
(-70.76638545, 42.974090225), never the NRHP point (-70.76660138899996, 42.974201605000076).

## Model / stages / heights

1. Massing: footprint-rooted blocks/roof forms per nomination (frame u at -15°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, tower/belfry/dormers as documented.

Eave 5.4/ridge 9.6m sanctuary from photo proportion (steep slate); belfry to 13.1 not in total_height (ridge). Unseen elevations follow documented rhythm. Mapillary not used.

## Stage 5 fix

5. North bays split onto their own walls (3 sanctuary bays on v=6.0, 2 lower chancel bays on v=5.1 — none floating); entrance porch given its gabled roof with king post/tie beam; paired doors modelled as two leaves; dark random-rubble stone texture with brick quoining strips replaces plain beige ashlar. Regression check: south/east arched rhythm unchanged, regular.

## Judge reviews

# Judge review — 01001352 St. Andrew's By-The-Sea
Judge agent: 30ed97ee-0195-41e3-abd5-bd66e1e0d86e (separate judge)
Final scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: North windows at u=3.0/6.5 sit on the sanctuary wall plane, floating outside the narrower chancel; move them onto the chancel wall and give the entrance porch its gable.
footprintProblem: none
Sanctuary-plus-lower/narrower-chancel massing, steep slate gables, round west window and open belfry with pyramidal cap match the photos.
South 3 arched sanctuary windows and east 3 round-arch windows (center taller) are correct in count and rhythm.
But the 5-bay north row is drawn on one plane across both blocks, so chancel bays float off the wall in the render.
Entrance porch is a slab instead of the gabled king-post porch, paired doors read as one arch, and random-rubble stone/brick quoining render as plain beige ashlar.

## Re-judge after stage 5
Re-judge scores: 4/4/4/3/4 = 3.80
Verdict: PASS
Largest discrepancy: Brick quoining is chunky full-height corner strips and window surrounds/rafter tails are still absent; refine quoins/surrounds.
footprintProblem: none
Stage-5 fix verified in code and render: north bays split 3-on-sanctuary/2-on-narrower-chancel, none floating; gabled king-post porch and two door leaves now read.
Dark stone texture (mean ~101,91,81 vs 138,124,111 at stage 3) plus brick quoins improve materials; south/east arched rhythm unchanged, no regression.
Improvement vs prior 3.40; remaining crudity is detail-level, not identity or massing.
