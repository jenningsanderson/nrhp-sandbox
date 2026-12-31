---
nrhp_ref: '82000315'
name: Jacob Tueller Sr. House
state: idaho
county: bear-lake
city: Paris
address: 165 E. 1st South
gers_id: 9c6a0170-2a9f-43ca-8484-931ea5f277e5
overture_version: 2
status: finished
held_reason: null
lon: -111.39712750000001
lat: 42.225007500000004
eave_height_m: 6.4
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000315.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000315.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000315
sculpt: sculpt.py
anchor:
  lon: -111.39712750000001
  lat: 42.225007500000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004c546f0d6cd95bc03f74417dcb1c454083177d0569d95bc03f74417dcb1c454083177d0569d95bc090662c9ace1c45404c546f0d6cd95bc090662c9ace1c45404c546f0d6cd95bc03f74417dcb1c4540
  bbox:
  - -111.39722
  - 42.22496
  - -111.397035
  - 42.225055
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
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

# 82000315 — Jacob Tueller Sr. House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story buff brick elaborated ell-plan; lateral block and cross wing roofs hipped, cross wing toward street with gable emerging left, inset enclosed foyer with open corner balcony above, open hip porch on Tuscan columns filling intersection; outset quoins, toothed band between stories, first-floor double outset segmental header courses with drops, upstairs plain segmental arches, heavy stone sills, tall intact corbelled chimney west, shaped shingle/round-arched gable light. Photo from southwest. Nomination text also calls it John Tueller Sr.

## Match decision

Nearest 9c6a0170 v2 dist3.4m area160m2 bbox15.2x10.5 fits lateral+cross wing+porch; point SE in street. Next 31m rejected.
Candidate 9c6a0170-2a9f-43ca-8484-931ea5f277e5 v2 score 36.6 dist 3.4m area 160.1m2.
Anchor = footprint ring vertex-mean (-111.39712750000001, 42.225007500000004), never the NRHP point
(-111.39699377599999, 42.224969559000044).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north, rotated 0 deg);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where shingle gables meet siding.

Heights eave 6.4 m / total 10.0 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.72, 0.58, 0.42, 1], roof [0.32, 0.28, 0.25, 1],
accent [0.1, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Name discrepancy in nomination noted; brick header detail simplified to bands/arches.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/3/3/4/4 = 3.6
Verdict: PASS
Largest discrepancy: North/rear brick elevations blank and gable light sits in hip slope; window heads round-arched not segmental
footprintProblem: none

Two-storey buff-brick ell-plan with hipped lateral/cross wings, inset foyer, corner balcony, open hip porch on columns, toothed band, quoin strips and tall west chimney matches southwest photo in massing and features. Footprint 160 m2 is filled with no dominating plinth; brick texture carries colour without double-darkening. Openings are proud dark sash, though arched and cross-gridded. Meets pass threshold.
