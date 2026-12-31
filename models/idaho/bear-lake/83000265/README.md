---
nrhp_ref: '83000265'
name: Kelsey, Robert, Bungalow
state: idaho
county: bear-lake
city: Paris
address: 24 E. 2nd, South
gers_id: ea5e1260-bddc-487d-9fec-b1e5124984e5
overture_version: 2
status: finished
held_reason: null
lon: -111.400225
lat: 42.222249
eave_height_m: 3.4
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000265.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000265.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000265
sculpt: sculpt.py
anchor:
  lon: -111.400225
  lat: 42.222249
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000027beda519cd95bc0554ca59f701c454027beda519cd95bc04145d5af741c45402c47c8409ed95bc04145d5af741c45402c47c8409ed95bc0554ca59f701c454027beda519cd95bc0554ca59f701c4540
  bbox:
  - -111.400284
  - 42.222187
  - -111.400166
  - 42.222311
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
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

# 83000265 — Kelsey, Robert, Bungalow

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"one-story cottage, rectangular in plan with a front-facing gable, centered entrance, and hip-roofed cross-facade porch supported on slender Tuscan columns"; buff brick, shaped shingle/bed molding main gable, two six-over-one attic sash in gable, wide cast sills, multi-light front door, two corbelled brick chimneys right of ridge. Photo view from northwest.

## Match decision

Nearest candidate 3.2m, 9.7x13.7m area133.3m2; rectangular gable-front plan fits. Next 27.8m rejected.
Anchor = footprint ring vertex-mean (-111.400225, 42.222249), never the NRHP point
(-111.40012696999997, 42.222211755000046).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing accent [0.10, 0.14, 0.18], proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled. Two-tone split kept where documented.

Heights eave 3.4 m / total 6.8 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.72, 0.58, 0.42, 1], roof [0.38, 0.36, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour; trim fixed cream.
Gaps: Beveled/patterned glass not modelled; plain sash.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: Patterned/beveled glass and shaped-shingle gable detail simplified
footprintProblem: none
Facade elevation has front gable with two attic sash, hip-roofed cross-facade porch on slender columns, centred entry and flanking windows; buff-brick texture and two corbelled chimneys match. Rectangular 9.7x13.7m footprint fits the rectangular plan.
