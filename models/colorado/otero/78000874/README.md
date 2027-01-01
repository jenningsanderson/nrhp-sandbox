---
nrhp_ref: 78000874
name: Lincoln School
state: colorado
county: otero
city: La Junta
address: 300 block W. 3rd St.
gers_id: 99b5e7a2-d5ff-4fff-ac04-47e2a05885ba
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.54797586666666
lat: 37.986145549999996
eave_height_m: 6.8
total_height_m: 14.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000874.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000874.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000874
sculpt: sculpt.py
anchor:
  lon: -103.54797586666666
  lat: 37.986145549999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000001a2f826b13e359c0d75fc0dc38fe424017e3b2c00de359c0242b1ac638fe424046674fb80de359c06fca260a3efe4240c00ef7ec14e359c09f7cd5253efe424019294af814e359c05bbadd2637fe4240a3cd716e13e359c0497dfe2037fe42401a2f826b13e359c0d75fc0dc38fe4240
  bbox:
  - -103.5481549
  - 37.9860574
  - -103.5477124
  - 37.9862716
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 2.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000874 — Lincoln School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; arcade entry, balcony. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

CITY, TOWN La Junta Colorado DESCRIPTION CONDITION —EXCELLENT _DETER10RATED X_GOOD _RUINS _FAIR _UNEXPOSED CHECK ONE CHECK ONE _UNALTERED KALTERED XORIGINALSITE MOVED DATF DESCRIBETHE PRESENT AND ORIGINAL (IF KNOWN) PHYSICAL APPEARANCE Exterior: Lincoln School fronts about 120 feet on Third Street. A flat-roofed, one-story section juts out to the front on the west. The main area is two stories with a gable roof. To the east is a one-story section with gable roof. Eight rectangular windows march across the west facade. A single flush brick grill decorates the projecting west section.

## Match decision

Chosen GERS `99b5e7a2-d5ff-4fff-ac04-47e2a05885ba` v4, score 90.0, dist 0.0 m,
area 737 m², sources Microsoft ML Buildings. score 90.0 dist 0.0m area 737m2 margin 85.2.
Anchor = footprint ring vertex-mean (-103.54797586666666, 37.986145549999996), never the NRHP point [-103.54783987799999, 37.98622083600003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 34.7×21.2 m block on footprint axes
   (u at 179.5°, front at +v), gable roof per nomination/photo.
2. Openings/features: 9 front bays × 2 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, porch, chimney; arcade entry, balcony.

Heights eave 6.8 m / total 14.0 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette brick walls [0.66, 0.42, 0.36, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 78000874 Lincoln School

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3/3/2.5/2.5/4 = 3.00 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: one-story west/east wings collapsed into single two-story gable block; arcade entry is token canopy, brick reads pale
footprintProblem: none
