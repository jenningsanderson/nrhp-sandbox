---
nrhp_ref: '83002098'
name: Case, J. I., Plow Works Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 2 E. California Ave.
gers_id: 8182a1de-f154-4b0a-9937-8e75c49b21ba
overture_version: 1
status: finished
held_reason: null
lon: -97.51191358
lat: 35.46507742
eave_height_m: 12
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002098.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002098.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002098
sculpt: sculpt.py
anchor:
  lon: -97.51191358
  lat: 35.46507742
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b3a6c354c46058c0659d3b0b8cbb41402a36e675c46058c0598ae42b81bb41407952cb7bc16058c07cd6901381bb414002c3a85ac16058c089e9e7f28bbb4140b3a6c354c46058c0659d3b0b8cbb4140
  bbox:
  - -97.511991
  - 35.4648766
  - -97.5118014
  - 35.4652113
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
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

# 83002098 — Case, J. I., Plow Works Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Three-story red-brick J.I. Case/Red Ball, south front three pilaster sections, little ornament except corbelled roofline bands, large casement windows, altered door/sign, other sides unfaced brick few windows.

## Match decision

Chosen GERS `8182a1de-f154-4b0a-9937-8e75c49b21ba` v1, score 55.9, dist 5.5 m,
area 604.5 m², candidate name 'J I Case Plow Works Building', sources ['OpenStreetMap'].
Rejected point-in Zios footprint east; chose named J I Case footprint 5.5 m west, score 55.9.
Anchor = footprint ring vertex-mean (-97.51191358, 35.46507742), never the NRHP point
(-97.51174198199999, 35.46514148800003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.2×37.0 m block (u at -180°, front at +v), roof form per nomination/photo.
2. Openings/features: 3 front bays, 7 side bays, 3 floor(s), rect openings, centred entry.
3. Refinement: documented features (cornice,bigdoor); sign lettering not modelled.

Heights eave 12 m / total 12.8 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 83002098 Case, J. I., Plow Works Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Three-story red-brick J.I. Case/Red Ball, south front three pilaster sections, little ornament except corbelled roofline bands, large casement windows, altered door/sign, other sides unfaced brick few windows. Model: 1. Massing: footprint-rooted 17.2×37.0 m block (u at -180°, front at +v), roof form per nomination/photo. 2. Openings/features: 3 front bays, 7 side bays, 3 floor(s), rect openings, centred entry. 3. Refinement: documented features (cornice,bigdoor); sign lettering not modelled. Match: score 55.9, dist 5.5 m, area 604.5 m², candidate name 'J I Case Plow Works Building', sources ['OpenStreetMap']. Rejected point-in Zios footprint east; chose named J I Case footprint 5.5 m west, score 55.9. Anchor = footprint ring vertex-mean (-97.51191358, 35.46507742), never the NRHP point (-97.51 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 2 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
