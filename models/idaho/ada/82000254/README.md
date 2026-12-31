---
nrhp_ref: '82000254'
name: Wellman Apartments
state: idaho
county: ada
city: Boise
address: 5th and Franklin Sts.
gers_id: 2a4e2123-c753-435a-bd6e-3f7e5ada0c4c
overture_version: 2
status: finished
held_reason: null
lon: -116.1955928125
lat: 43.6187579375
eave_height_m: 9.2
total_height_m: 10.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000254.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000254.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000254
sculpt: sculpt.py
anchor:
  lon: -116.1955928125
  lat: 43.6187579375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000055890d71870c5dc0167ce42032cf4540bce7c072840c5dc04d3ff2182fcf4540e0360994830c5dc0a59828e730cf4540fe1e0604840c5dc022a0675831cf45404d52f41b810c5dc06720e05a37cf4540b75b374a830c5dc04286449039cf45408ca2073e860c5dc08c92a17433cf4540d3f2a89d860c5dc068a219d533cf454055890d71870c5dc0167ce42032cf4540
  bbox:
  - -116.1957667
  - 43.6186248
  - -116.1953802
  - 43.6189442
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

# 82000254 — Wellman Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

two-story flat-roofed on tall daylight basement, brick/concrete Georgian revival, minimally T-shaped plan front block extended about eight feet beyond rear wing, concrete basement scored as stone, round-arched centred entrance with striated tympanum to top of first story, multiple-light sash with sidelights above, four six-over-six sashes either side paired outside/individual inside, precast panels between floors, galvanized cornice and parapet with mock balustrade panels, brick quoins, plan 58ft6in wide front, 43ft rear wing, depth 105ft6in. Photo view from southeast.

## Match decision

Chosen 2a4e2123 dist0.8 area456m2 T-outline 32.3 deep x 18.0 front vs documented 32.2x17.8m; c62c9d4d rejected as rear neighbour. Hence none. Extant 2016.
Anchor = footprint ring vertex-mean (-116.1955928125, 43.6187579375), never the NRHP point
(-116.19550240999996, 43.618737846000045).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 54.8 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 9.2 m / total 10.1 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.56, 0.34, 0.26, 1], roof [0.4, 0.38, 0.36, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Mock balustrade as parapet panels/band; basement windows simplified.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82000254 Wellman Apartments (stage-3)
Scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Mock-balustrade parapet, brick quoins and precast inter-floor panels are absent; rear wing end is blank.
footprintProblem: none
Evidence: NPS/photo: two-story flat-roof brick/concrete Georgian revival on tall daylight basement, minimally T plan 58'6" front/105'6" deep, round-arch centred entrance, paired/individual six-over-six sash, cornice/parapet mock balustrade. Render: T mass, basement, entrance, front/side window rhythm and brick texture credible; footprint 456 m2 matches documented plan. Candidate==stage-3.
