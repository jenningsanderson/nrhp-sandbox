---
nrhp_ref: '82000212'
name: Immanuel Methodist Episcopal Church
state: idaho
county: ada
city: Boise
address: 1406 Eastman
gers_id: 6c59aa9d-87c2-418f-89d8-45a20cb4ae25
overture_version: 2
status: finished
held_reason: null
lon: -116.2049437
lat: 43.63043855
eave_height_m: 6.8
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000212.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000212.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000212
sculpt: sculpt.py
anchor:
  lon: -116.2049437
  lat: 43.63043855
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000022ed35f31a0d5dc0afc10cd7b4d04540e97c7896200d5dc009f368f4b4d04540f5b468a6200d5dc08ea1ad94afd045406fe6a1001b0d5dc035705177afd0454022ed35f31a0d5dc0afc10cd7b4d04540
  bbox:
  - -116.2051178
  - 43.6303548
  - -116.2047699
  - 43.6305223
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

# 82000212 — Immanuel Methodist Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"Romanesque eclectic frame, stone veneer lower, stucco large gables, single tall story over tall basement, auditorium at corner crossed gables facing south, annex lower, approx 90ft long, stone corner porch beveled Tudor-arched portal, crenellated parapet, large round-arched windows spanning two levels". Photo front corner.

## Match decision

Point-in chosen 6c59aa9d v2 score90 dist0 area503m2, 27.9x18.5m matching documented ~90ft length; b07c4867 north neighbour rejected.
Anchor = footprint ring vertex-mean (-116.2049437, 43.63043855), never the NRHP point
(-116.20489184099995, 43.63041881000004).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 6.8 m / total 11.6 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.6, 0.54, 0.46, 1], roof [0.36, 0.34, 0.32, 1],
accent [0.10, 0.14, 0.18, 1], texture ashlar; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Crenellation as parapet band; stained glass plain dark.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/4/3/4/4 = 3.6
Verdict: PASS
Largest discrepancy: outset beveled stone corner porch with crenellated parapet and steps reduced to a flush arched portal
footprintProblem: none

Crossed broad gables over the auditorium, lower annex with hipped-down roof, stone-veneer lower walls under stucco gables, and tall round-arched windows spanning two levels all match text and photo, and the plan fills the point-in footprint at the documented length. Porch crenellation, steps and basement lights are simplified, but the church remains clearly legible.
