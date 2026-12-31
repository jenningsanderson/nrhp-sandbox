---
nrhp_ref: '95001508'
name: Jackson, George, House
state: colorado
county: ouray
city: Ridgway
address: 129 Citadel Dr.
gers_id: f70ffa5e-1aad-4f3c-8a29-de2d31b752e8
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.70385966666667
lat: 38.08688733333333
eave_height_m: 7.6
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001508.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001508.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001508
sculpt: sculpt.py
anchor:
  lon: -107.70385966666667
  lat: 38.08688733333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f5a276bf0aed5ac0d3bce3141d0b4340f5a276bf0aed5ac0371ac05b200b4340b8567bd80bed5ac0371ac05b200b4340b8567bd80bed5ac0a2d0b2ee1f0b43403b014d840ded5ac0a2d0b2ee1f0b43403b014d840ded5ac0d3bce3141d0b4340f5a276bf0aed5ac0d3bce3141d0b4340
  bbox:
  - -107.70395
  - 38.086825
  - -107.703781
  - 38.086925
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.0
  - 3.5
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

# 95001508 — Jackson, George, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; cross-gable simplified to main gable + cross wing + tower. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence

2.5-story Queen Anne cross-gabled, sandstone foundation, solid masonry red brick, steeply pitched dark-brown metal roof; 2.5-story rectangular tower at junction west/south gables terminating enclosed porch; large patterned brick chimney west gable ridge, smaller east; tan sandstone watertable/lintels/sills/quoins; porches fill gable intersections except NE, wood decks squared columns brackets frieze shed metal roofs; first-story bay windows south/west gable ends; 1/1 double-hung, round-arched gable windows sandstone hoods; symmetrical pairs north/east gables.

## Match decision

Chosen GERS `f70ffa5e-1aad-4f3c-8a29-de2d31b752e8` v2, score 90.0, dist 0.0 m,
area 151.7 m², sources OpenStreetMap, Microsoft ML Buildings. point-in-footprint score90 area152m2 14.8x11.1m margin67.
Anchor = footprint ring vertex-mean (-107.70385966666667, 38.08688733333333), never the NRHP point
(-107.70392196599994, 38.08686936700008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.5×10.5 m block on footprint axes (u at 0°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (see sculpt.py stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/tower/steps as documented (stage 3); lettering not modelled.

Heights eave 7.6 m / total 11.0 m from nomination form and photo proportion.
Wall [0.6, 0.3, 0.22, 1] roof [0.32, 0.24, 0.2, 1] accent [0.82, 0.74, 0.6, 1] texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Independent judge — 95001508 Jackson, George, House (ouray, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 3/2.5/2/3.5/4 = 3.00
Verdict: HELD
Largest discrepancy: 2.5-story corner tower, wraparound porches with columns/brackets, bay windows and sandstone quoins (photo detail) are missing; cross-gable block is otherwise plain with sparse windows.
footprintProblem: none

Footprint point-in, size good. Red brick/dark roof palette correct. Fix tower, porches, bays, quoins/trim.
