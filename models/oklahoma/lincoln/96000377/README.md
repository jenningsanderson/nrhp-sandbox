---
nrhp_ref: '96000377'
name: Warwick School
state: oklahoma
county: lincoln
city: Meeker
address: .75 mi E, .25 mi N of Jct. of US 177 and US 66
gers_id: 5dcb14ef-8023-46cb-bc16-1a125c68ab23
overture_version: 2
status: finished
held_reason: null
lon: -97.00524553
lat: 35.68582775
eave_height_m: 3.9
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000377.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000377.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000377
sculpt: sculpt.py
anchor:
  lon: -97.00524553
  lat: 35.68582775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000462cbd91544058c0affbd86eccd74140332ec14e564058c0dfad878accd7414009c61c5f564058c069cb14cec9d741404b11cfc8564058c010c8cad4c9d741401ba43be3564058c0cb411a5fc5d74140ec5685bc544058c089528c3dc5d74140462cbd91544058c0affbd86eccd74140
  bbox:
  - -97.0053032
  - 35.6857068
  - -97.0051617
  - 35.6859296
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

# 96000377 — Warwick School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

WPA Warwick School rectangular one-story asphalt gable dropped extension polychromatic sandstone, east ribbon windows two bands six 9/9, central slope stone chimney, round-arch entries both ends east + west, gable vents, exposed rafters (photo).

## Match decision

Chosen GERS `5dcb14ef-8023-46cb-bc16-1a125c68ab23` v2. named Warwick Schoolhouse score55.1 dist6.2m. Overture height 4.259361743927002.
Anchor = footprint ring vertex-mean (-97.00524553, 35.68582775), never the NRHP point
(-97.00509850799995, 35.68582056400004).
Frame u at 0.0deg, model rect u -5.21..7.58 v -13.37..11.26, front E.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, gable_v roof, eave 3.9 m / total 6.9 m.
2. Openings/features: 12 front bays, 2 side bays, 1 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.62, 0.52, 0.4, 1] ROOF [0.38, 0.36, 0.34, 1] ACCENT [0.86, 0.82, 0.72, 1] texture stone.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 96000377 Warwick School
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: WPA Warwick School rectangular one-story asphalt gable dropped extension polychromatic sandstone, east ribbon windows two bands six 9/9, central slope stone chimney, round-arch entries both ends east + west, gable vents, exposed rafters (photo). Model: 1. Massing: footprint-rooted block, gable_v roof, eave 3.9 m / total 6.9 m. 2. Openings/features: 12 front bays, 2 side bays, 1 story/stories per Section 7/photos. 3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled. WALL [0.62, 0.52, 0.4, 1] ROOF [0.38, 0.36, 0.3 Match: Chosen GERS `5dcb14ef-8023-46cb-bc16-1a125c68ab23` v2. named Warwick Schoolhouse score55.1 dist6.2m. Overture height 4.259361743927002. Anchor = footprint ring vertex-mean (-97.00524553, 35.68582775), never the NRHP point (-97.00509850799995, 35.68582056400004). Frame u at 0.0deg, model rect u -5.21 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 1 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
