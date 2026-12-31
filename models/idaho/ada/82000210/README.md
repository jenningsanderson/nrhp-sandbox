---
nrhp_ref: '82000210'
name: Hunt, E. F., House
state: idaho
county: ada
city: Meridian
address: 49 E. State
gers_id: 256a6824-db98-49d3-8f9c-55b13ec7d219
overture_version: 3
status: finished
held_reason: null
lon: -116.3923295
lat: 43.61264
eave_height_m: 3.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000210.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000210.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000210
sculpt: sculpt.py
anchor:
  lon: -116.3923295
  lat: 43.61264
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000341800c1d195dc0d4d51d8b6dce45400341800c1d195dc0dc627e6e68ce4540c39fe1cd1a195dc0dc627e6e68ce4540c39fe1cd1a195dc0d4d51d8b6dce45400341800c1d195dc0d4d51d8b6dce4540
  bbox:
  - -116.392398
  - 43.612562
  - -116.392261
  - 43.612718
publishable: true
footprint_problem: one-of-several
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

# 82000210 — Hunt, E. F., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"one-and-a-half bungalow complex roof: side gables from hip-and-ridge, front gabled wall dormer, broad hip porch across facade, projecting rafters, clapboards, flared base, square porch posts, triple parlor window left of entry; clapboard two-car garage auxiliary". Photo front.

## Match decision

Chosen 256a6824 v3 dist0.6 area190m2, 11.0x17.2m containing house+garage in one outline, hence one-of-several; fb93f999 east neighbour rejected. House inset south, garage north within outline.
Anchor = footprint ring vertex-mean (-116.3923295, 43.61264), never the NRHP point
(-116.39225395899996, 43.612658647000046).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 3.6 m / total 7.6 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.8, 0.74, 0.62, 1], roof [0.36, 0.33, 0.3, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Rafter tails/brackets simplified; screened porch open columns.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/3/3/3/4 = 3.2
Verdict: HELD
Largest discrepancy: rear elevation is blank clapboard and the garage gets a flat cap roof; front windows are oversized dark slabs
footprintProblem: one-of-several

House-plus-garage within one outline is one-of-several, not a cap, and the plan fit, broad hip porch, front wall dormer and triple parlor window are recognisable. Complex roof geometry is messy in iso, rafter tails/flared base are absent, and sparse rear/side openings keep the mean below pass.

Fix round (stage-5, one round, scores/verdict unchanged): rear elevation and garage rear/sides fenestrated, rear door added; garage gable roof steepened (no flat cap); front triple sash and dormer sash narrowed; rafter tails added. Plinth cap clipped.

## Re-judge (stage-5)

Scores: 3/4/3/3/4 = 3.4
Verdict: HELD
Largest discrepancy: complex hip-and-gable roof geometry remains messy in iso and rafter/flared-base detail is barely legible
footprintProblem: one-of-several

Candidate byte-identical to stage-5. Broad hip porch, front wall dormer, narrowed triple sash, fenestrated rear and garage with steepened gable roof verified; house-plus-garage one-of-several is not a cap, but the mean remains below 3.5.

## Final re-judge (stage-6)

Final scores: 3/4/3/4/4 = 3.6
Verdict: PASS
Largest discrepancy: complex hip-and-gable roof intersections remain slab-like in iso, with figure-four brackets and flared base barely legible
footprintProblem: one-of-several

Independent z-buffered textured render of candidate.gltf (byte-identical to rounds/stage-6.gltf) against NPS Section 7 and photo: broad hip porch on square posts with rafter tails, front gabled wall dormer, triple parlor window left of entry, side gables, fenestrated rear, and clapboard two-car garage with gable roof all read in clapboard texture. House-plus-garage in one outline is one-of-several and is not a cap, since both are modelled inside it. No category below 3 and footprint fit is 4.
