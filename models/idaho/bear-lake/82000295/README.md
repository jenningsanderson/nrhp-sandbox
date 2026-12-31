---
nrhp_ref: '82000295'
name: Price, Robert, House
state: idaho
county: bear-lake
city: Paris
address: N. 1st, West at W. 1st, North
gers_id: cd4298f8-493f-41d5-a663-d3807042c566
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.404449
lat: 42.2293905
eave_height_m: 5.2
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000295.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000295.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000295
sculpt: sculpt.py
anchor:
  lon: -111.404449
  lat: 42.2293905
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000056d636c5e3d95bc0e2e82add5d1d454056d636c5e3d95bc0f5bbb0355b1d4540da1ce736e1d95bc0f5bbb0355b1d4540da1ce736e1d95bc0e8a562635e1d454056d636c5e3d95bc0e2e82add5d1d4540
  bbox:
  - -111.404527
  - 42.229346
  - -111.404371
  - 42.229443
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000295 — Price, Robert, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Robert Price house 1887: tall 1.5-story shiplap I-house core narrow end street east, jerkin-headed front gable and short ells both sides, one-story hip-roofed rear section wrapping back merging ells and porches filling front intersections, one-story Italianate bay centred facade blind door double round-arched lights above, left primary porch turned posts pedimented overdoor, rugged stone foundation, corbelled interior chimney + modern north exterior chimney. Photo from southeast.

## Match decision

Assumptive nearest chosen cd4298f8 v2 score28.5 dist11.5m area126m2 12.8x10.8m (score<34, <=25m); identity unsure-match, 240f4e86 farther rejected.
Anchor = footprint ring vertex-mean (-111.404449, 42.2293905), never the NRHP point
(-111.40423169699994, 42.229357271000026).
footprintProblem: unsure-match

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 5.2 m / total 7.8 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.8, 0.76, 0.68, 1], roof [0.4, 0.36, 0.32, 1],
accent [0.1, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Ell/porch extents compressed to footprint; jerkin heads approximated hip insets.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82000295

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Jerkin-headed gables do not read: the front and ell roofs are plain hips/pyramids, and the rear section is a blank cream block.
footprintProblem: unsure-match

Tall 1.5-story narrow-end-east massing, centred one-story bay with blind door above, side porches, stone foundation band and north exterior chimney follow Section 7, but the bay is a black slab and clipped-gable profiles are absent. Identity is an assumptive nearest footprint 11.5 m from the NRHP point, so unsure-match caps the verdict.

## Fix round (stage-5)

Jerkin-headed front gable and ell roofs replacing plain hips/pyramids; rear section in wall material instead of blank cream; bay rebuilt as framed sash trio, blind door in wall infill with plain double lights, stone-tone foundation. Unsure-match cap remains; no identity evidence fabricated.
Scores/verdict above unchanged; separate re-judge follows.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Identity is an assumptive nearest footprint 11.5 m from the NRHP point, so unsure-match caps the verdict; the blind door above the bay reads as a textured panel without clear double round-arched lights.
footprintProblem: unsure-match

Fix verified: jerkin-headed front gable and ell roofs replace plain hips/pyramids, rear section is wall material instead of blank cream, bay rebuilt as framed sash trio, blind door in wall infill, stone-tone foundation. Tall narrow-end-east massing, centred bay, side porches and north exterior chimney follow the evidence with no regression.
