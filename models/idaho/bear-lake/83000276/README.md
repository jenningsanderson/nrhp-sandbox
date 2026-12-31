---
nrhp_ref: '83000276'
name: Taylor's Candy Factory
state: idaho
county: bear-lake
city: Paris
address: Main St.
gers_id: b1e7c153-41f4-466d-8350-a02ac2d4f2c1
overture_version: 2
status: finished
held_reason: null
lon: -111.401354
lat: 42.2283715
eave_height_m: 3.6
total_height_m: 5.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000276.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000276.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000276
sculpt: sculpt.py
anchor:
  lon: -111.401354
  lat: 42.2283715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000594c6c3eaed95bc0725298f7381d4540594c6c3eaed95bc0348463963d1d4540dbc2f352b1d95bc0348463963d1d4540dbc2f352b1d95bc0725298f7381d4540594c6c3eaed95bc0725298f7381d4540
  bbox:
  - -111.401448
  - 42.228301
  - -111.40126
  - 42.228442
publishable: true
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83000276 — Taylor's Candy Factory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"small frame commercial structure faces east on Main Street, rectangular plan, front-facing gabled roof masked by rectangular false front"; exposed rafters, shiplap horizontal sides/false front vertical panels under display windows, display windows flank beveled inset entry six large lights each, transom door, large multi-light right side window, two small high south rear windows, contiguous gabled garage rear opening north. Photo view from southeast.

## Match decision

Point-in chosen 15.5x15.6m area241.5m2 score90 dist0 merges store+rear garage; store inset southern strip, garage lower north-west block, remainder plinth.
Anchor = footprint ring vertex-mean (-111.401354, 42.2283715), never the NRHP point
(-111.40143796499996, 42.22833138900006).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing accent [0.10, 0.14, 0.18], proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled. Two-tone split kept where documented.

Heights eave 3.6 m / total 5.7 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.88, 0.85, 0.78, 1], roof [0.38, 0.36, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour; trim fixed cream.
Gaps: Six-light display glazing as plain large sash with mullion strips.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: False front too low to mask the gabled roof; garage is a separated beige block on a half-empty plinth
footprintProblem: one-of-several
Display windows flanking inset entry and long shiplap side are present, but the defining tall rectangular false front in text/photo does not read, and store/garage placement within the merged square outline is weak.
Fix round (stage 5): false front raised to 5.7m with cornice and vertical panel strips, masking the lowered 4.65m gable ridge; garage made contiguous with the store in wall material (no separated cream block); quiet plinth. Scores/verdict unchanged; awaiting separate re-judge.

Final scores: 3/4/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Merged square outline leaves a prominent empty plinth quadrant beside the contiguous store/garage
footprintProblem: one-of-several
East/front elevation now shows the tall false front with cornice and vertical panel strips masking the gable ridge, display windows flanking the inset entry; north/south ends and iso show the long shiplap side, side/rear windows and garage contiguous in wall material, matching text/photo. Store-plus-garage in one outline is one-of-several, not a cap; no regression.
