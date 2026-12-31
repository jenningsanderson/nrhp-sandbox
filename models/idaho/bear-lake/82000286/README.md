---
nrhp_ref: '82000286'
name: Old LDS Tithing/Paris Post Building
state: idaho
county: bear-lake
city: Paris
address: Main St.
gers_id: 7363d788-a671-43d8-be30-b9f5625f0329
overture_version: 2
status: finished
held_reason: null
lon: -111.40140325
lat: 42.225660500000004
eave_height_m: 4.8
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000286.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000286.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000286
sculpt: sculpt.py
anchor:
  lon: -111.40140325
  lat: 42.225660500000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005feffe78afd95bc063ec8497e01c45405feffe78afd95bc05c936e4be41c4540ab3e575bb1d95bc05c936e4be41c4540ab24b20fb2d95bc063ec8497e01c45405feffe78afd95bc063ec8497e01c4540
  bbox:
  - -111.401493
  - 42.225604
  - -111.401335
  - 42.225717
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

# 82000286 — Old LDS Tithing/Paris Post Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Old LDS Tithing/Paris Post building Main St 1880s: unglazed brick facing east, tall T-plan clipped gables three directions bed molding, segmental-arch outlines, semicircular blind arch front gable left, casement sets replacing arched openings, door north wing flanked casements, rough stone foundation, corbelled chimney north end lateral wing, modern chimney rear south, concrete entry slab in cross intersection. Lettering not modelled. Photo from east.

## Match decision

Point-in chosen 7363d788 v2 score90.0 dist0.0 area141m2 13.0x12.6m; distinct from Stake Office 8106f7ed south (82000280).
Anchor = footprint ring vertex-mean (-111.40140325, 42.225660500000004), never the NRHP point
(-111.40148146499996, 42.22562937400005).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 4.8 m / total 6.8 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.55, 0.36, 0.28, 1], roof [0.6, 0.58, 0.55, 1],
accent [0.1, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Stage-6 eight-light casements with segmental-arch outlines; rear openings at documented counts.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82000286

Scores: 3/2/2/4/4 = 3.00
Verdict: HELD
Largest discrepancy: Clipped gables in three directions are replaced by plain pyramid/hip roofs, and the semicircular blind arch renders as a dark arched window set in the roof plane.
footprintProblem: none

T-plan, unglazed red brick texture and light roof match the text/photo, and the point-in-footprint match is distinct from the Stake Office south. However tall proportions are lost, casement sets are oversized square black slabs, the infilled left-front door and segmental-arch outlines are absent, and a cream slab stands at the cross intersection. Openings and features are below standard.

## Fix round (stage-5)

Clipped (jerkin-head) gables in both wing directions replacing pyramid/hip roofs; semicircular blind arch now wall-infilled with pale outline inside the east gable face (not a dark window in the roof plane); infilled door in brick infill, casements reduced to framed sash, entry slab/foundation in ground/stone tone.
Scores/verdict above unchanged; separate re-judge follows.

Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Casements remain plain dark framed slabs without divided lights or segmental-arch outlines, and the semicircular blind arch reads only as a small pale arc high in the east gable.
footprintProblem: none

Fix verified: clipped jerkin-head gables now read in both wing directions instead of pyramid/hip roofs, blind arch is wall-infilled with pale outline inside the gable face, infilled door is brick, entry/foundation are ground/stone tone. T-plan, unglazed red brick and light roof match text/photo and the point-in match is sound, with no regression; squat proportions in the east elevation and plain openings keep the mean below 3.5.

## Fix round (stage-6)
Casements rebuilt as documented eight-light sets (paired sashes, each 2x4 divided lights, pale frame/muntins, dark glazing proud of wall) with pale segmental-arch outlines of the original narrower openings above each set and the infilled door. Tall proportions: eave raised 4.4 -> 4.8 m with total held at 6.8 m, taller casements, documented bed molding added at the eave, semicircular blind arch enlarged (r 0.38 -> 0.50 m) in the east gable face, entrance door white as photographed. Scores/verdict above unchanged; separate re-judge follows.

Final scores: 3/4/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: The east gable is still shallower and squatter than the tall clipped gable in the photograph, and the semicircular blind arch reads only as a pale arc rather than a dark recessed semicircle.
footprintProblem: none

Stage-6 fix verified in the east/west/south/north/iso renders of candidate.gltf (byte-identical to rounds/stage-6.gltf): casements are now divided-light paired sets (eight lights per sash, pale frames/muntins) in the documented positions flanking the white entrance door and on the left front, each with a pale segmental-arch outline above, matching the infilled left door's arch. The raised eave, taller casements and bed molding give the east elevation taller proportions than stage-5, clipped gables read in both wing directions, and unglazed brick, light roof, chimneys and the point-in T-plan footprint are unchanged with no regression. Massing/features remain the weak categories but no longer hold the mean below the pass line.
