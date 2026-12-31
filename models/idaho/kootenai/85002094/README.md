---
nrhp_ref: '85002094'
name: Cougar Gulch School III
state: idaho
county: kootenai
city: Post Falls
address: Cougar Gulch Rd.
gers_id: 6facb8a7-2236-4c95-acbf-505974a5b948
overture_version: 4
status: finished
held_reason: null
lon: -116.92226897999998
lat: 47.63668018
eave_height_m: 3.4
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002094.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002094.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002094
sculpt: sculpt.py
anchor:
  lon: -116.92226897999998
  lat: 47.63668018
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000085c88e32073b5dc0966c86657dd14740da59f44e053b5dc067e8e96d7dd14740aad55757053b5dc0c440d7be80d147405644f23a073b5dc0f4c473b680d1474085c88e32073b5dc0966c86657dd14740
  bbox:
  - -116.9223163
  - 47.6366393
  - -116.922199
  - 47.6367415
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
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

# 85002094 — Cougar Gulch School III

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

21x30ft one-story wood-frame school, shed-roofed rear (south) addition, corrugated metal gable roof, painted clapboard, shingled gable ends with figure-four brackets, open eaves exposed rafters, boarded window bank over half of east facade, front porch removed, brick chimney offset back from north ridge, small boarded attic opening centered in front gable above five-panel door. Photo from northeast.

## Match decision

top candidate score29.5 dist10.5m area96.8m2 bbox8.8x11.3m fits documented school+rear addition; same point/candidate also listed for McGuires School (85002098, 50x60ft stone) which it cannot be, so identity assigned here by size/form convergence. Chosen 6facb8a7-2236-4c95-acbf-505974a5b948 v4 score 29.5, dist 10.5 m,
area 96.8 m2. Anchor = footprint ring vertex-mean (-116.92226897999998, 47.63668018),
never the NRHP point (-116.92221801499994, 47.63654502500003).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 90 degrees).
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as documented;
   lettering not modelled.

Heights eave 3.4 m / total 6.0 m from nomination form, documented dimensions
and photo proportion. Wall [0.93, 0.93, 0.91, 1], roof [0.62, 0.64, 0.65, 1], accent [0.55, 0.52, 0.48, 1], texture clapboard.
Gaps: heights and some bay positions from photo proportion where text is silent.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/4/3.5/3.5/4 = 3.80
Verdict: PASS
Largest discrepancy: Chimney is a stub on ridge and figure-four brackets read as small ticks
footprintProblem: none
