---
nrhp_ref: '82000214'
name: Jefferson, W. E., House
state: idaho
county: ada
city: Boise
address: 1117 N. 8th St.
gers_id: c4bb9779-dd78-4d54-9ee4-58f9b3d95018
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.1978745
lat: 43.624288
eave_height_m: 3.9
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000214.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000214.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000214
sculpt: sculpt.py
anchor:
  lon: -116.1978745
  lat: 43.624288
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b4e55c8aab0c5dc053ec681ceacf4540b4e55c8aab0c5dc0b35c363ae7cf45407a354069a80c5dc0b35c363ae7cf45407a354069a80c5dc053ec681ceacf4540b4e55c8aab0c5dc053ec681ceacf4540
  bbox:
  - -116.19797
  - 43.624244
  - -116.197779
  - 43.624332
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000214 — Jefferson, W. E., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"late Queen Anne-colonial cottage, rectangular low one-and-a-half, symmetrical, outset cross-facade porch inset from corners, deep hipped roof front-to-back ridge, gabled dormers left right front, square coffered porch posts, beveled south bay, flared eaves". Photo front.

## Match decision

Chosen c4bb9779 v2 dist0.5 area150m2, 15.4x9.7m; b08f81c9 north neighbour (3.9m) rejected by point/address order.
Anchor = footprint ring vertex-mean (-116.1978745, 43.624288), never the NRHP point
(-116.19778285099994, 43.62433641900003).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 3.9 m / total 7.9 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.72, 0.64, 0.52, 1], roof [0.42, 0.4, 0.38, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Coffering/keystones simplified.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/3/2/3/4 = 3.0
Verdict: HELD
Largest discrepancy: beveled south bay rendered as a thin clapboard fin; gabled dormers lack pedimented gables
footprintProblem: none

Rectangular low 1.5-story massing, hipped roof, cross-facade porch on square posts and clapboard walls fit the footprint well. Dormers are boxy with flat caps, flared eaves and coffered/keystone detail are absent, and the bay fin is a real geometry defect, keeping it below pass.

Fix round (stage-5, one round, scores/verdict unchanged): south bay rebuilt as a true beveled bay (was a thin fin) inside outline with sash on front and bevels; dormers given pediment triangles/keystone; flared eave band added. Plinth cap clipped.

## Re-judge (stage-5)

Scores: 3/3/3/3/4 = 3.2
Verdict: HELD
Largest discrepancy: gabled dormers remain small against the prominent pedimented dormers in the NPS photo
footprintProblem: none

Candidate byte-identical to stage-5. True beveled south bay with front/bevel sash inside outline, dormer pediments/keystone, flared eave band, deep hipped roof and cross-facade porch on square posts verified; mean remains below the 3.5 pass threshold.

## Final re-judge (stage-6)

Final scores: 4/3/3/3/4 = 3.4
Verdict: HELD
Largest discrepancy: emphatic tall pedimented dormers are squat with slab-like side-dormer roofs, and coffered posts, keystones and dormer shingle bands are simplified away
footprintProblem: none

Independent z-buffered textured render of candidate.gltf (byte-identical to rounds/stage-6.gltf) against NPS Section 7 and photo: low rectangular 1.5-story massing, deep hipped roof to a front-to-back ridge, cross-facade porch inset from the corners on square posts, left/right/front dormers, beveled south bay with front/bevel sash, and clapboard walls all read. Dormer prominence and classical detail still fall short of the photo. Mean below the 3.5 pass threshold; ships held with quality noted.
