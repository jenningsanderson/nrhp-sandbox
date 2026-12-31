---
nrhp_ref: '82004940'
name: Joseph Rich Barn
state: idaho
county: bear-lake
city: Paris
address: W. 2nd South
gers_id: df644215-11e9-4b03-9f5b-e77a2855cfcb
overture_version: 2
status: finished
held_reason: null
lon: -111.40213299999999
lat: 42.2228725
eave_height_m: 4.6
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004940.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004940.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004940
sculpt: sculpt.py
anchor:
  lon: -111.40213299999999
  lat: 42.2228725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f46f97fdbad95bc00da661f8881c45404562821abed95bc0c6f99b50881c45404562821abed95bc098dd9387851c4540f46f97fdbad95bc098dd9387851c4540f46f97fdbad95bc00da661f8881c4540
  bbox:
  - -111.402228
  - 42.222825
  - -111.402038
  - 42.22293
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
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

# 82004940 — Joseph Rich Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

'Roofless shell of a large log example of the tall Paris barn with lean-to wings'; central hewn logs half-dovetail notches, split pole chinking, remains of hay opening south gable; lean-tos right/left, one frame garage, one boards flat tiers false corner timbering with shingled roof about forty-five degrees, batten gables. Deteriorated 1979. Photo from southeast.

## Match decision

Nearest df644215 v2 dist2.4m area165m2 bbox15.7x11.6 fits central barn plus both lean-tos; point SE. Next 27m rejected.
Candidate df644215-11e9-4b03-9f5b-e77a2855cfcb v2 score 37.6 dist 2.4m area 164.5m2.
Anchor = footprint ring vertex-mean (-111.40213299999999, 42.2228725), never the NRHP point
(-111.40200906899997, 42.22283559600004).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north, rotated 0 deg);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where shingle gables meet siding.

Heights eave 4.6 m / total 7.8 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.35, 0.27, 0.2, 1], roof [0.32, 0.28, 0.25, 1],
accent [0.1, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Modelled as documented roofless central shell (gable walls, no central roof), lean-to roofs retained.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/2/3/2/4 = 2.8
Verdict: HELD
Largest discrepancy: Lean-to volumes are plain cream with open white gaps at central gable; hay opening/doors are glazed cross-grid panels
footprintProblem: none

Central roofless log shell with gable walls and both lean-tos correctly fills 164 m2 footprint in plan, dark log colour is apt. But lean-to board/garage walls render untextured cream, lean-to roof junctions leave background gaps in south/north elevations, and openings invent domestic glazing instead of hay opening and batten doors. Held on openings/materials.

Fix round (stage-5, candidate byte-identical, no stage-4): both lean-tos in wall (board/log) material; triangular gaps at central gable closed south+north (west lean-to roof restored); hay opening plain dark frameless, batten doors frameless with batten strips, north door + west opening added. Scores/verdict unchanged pending re-judge.

Final scores: 3/4/3/4/4 = 3.6
Verdict: PASS
Largest discrepancy: Uniform dark log/board texture with herringbone gable UVs; lean-to board vs log differentiation weak
footprintProblem: none
Fixes verified: both lean-tos in wall material, triangular gaps at central gable closed south/north, hay opening plain dark frameless, batten doors frameless with strips, north door and west opening added. Roofless central log shell with gable walls and both lean-tos fills footprint in plan with open centre.
