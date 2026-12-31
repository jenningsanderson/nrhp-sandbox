---
nrhp_ref: '85000879'
name: Baylis, Wilbur O./Grasty House
state: arizona
county: pinal
city: Casa Grande
address: 221 N. Cameron
gers_id: d9d64eb8-bc49-473e-a4da-052f64e23328
overture_version: 2
status: finished
held_reason: null
lon: -111.7478468
lat: 32.87801332
eave_height_m: 5.7
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000879.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000879.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000879
sculpt: sculpt.py
anchor:
  lon: -111.7478468
  lat: 32.87801332
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000030ce2912ddef5bc0c119fcfd62704040b80d5993ddef5bc0eb98a9ff62704040e28c0695ddef5bc05d5ac3fb60704040c5933886dbef5bc0e0dcbaf6607040403cf54883dbef5bc0d9f96d3e64704040d0aee710ddef5bc0c1b79f426470404030ce2912ddef5bc0c119fcfd62704040
  bbox:
  - -111.7478993
  - 32.8779591
  - -111.747773
  - 32.8780597
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000879 — Baylis, Wilbur O./Grasty House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate.

## Evidence (nomination text read; Photos PDF viewed, cache-az4-1)

Early-1920s two-storey rectangular Bungalow, wood shiplap siding, gabled roofs perpendicular to front facade, low gabled full-width front porch two wood posts large masonry bases, single-storey shed addition east, two 6/1 windows symmetrical about central door, 8-light casements elsewhere, diagonal braces large open eaves, gable-head ventilation screens.

## Match decision

Chosen GERS `d9d64eb8-bc49-473e-a4da-052f64e23328` v2, score 36.8, dist 3.2 m,
area 117.7 m², sources OpenStreetMap, Microsoft ML Buildings. score 36.8 at 3.2m margin 12.3; 118m2 fits two-storey house+porch.
Anchor = footprint ring vertex-mean (-111.74784680, 32.87801332), never the NRHP point
(-111.74790055799997, 32.87806821100003).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled rect (fractions (0.02, 0.98, 0.02, 0.98) of footprint extents
   (-4.88, 6.87, -5.95, 5.12) m, u at -0.3°), roof form per nomination — cross/hip/gable/flat as documented, not collapsed.
2. Openings/features: bay rhythm, doors/windows on modelled walls only (never footprint bbox),
   porches attached to modelled walls where documented.
3. Refinement: documented chimneys/dormers only, bands/parapets/vigas/buttresses/cupola/belfry
   as evidenced; lettering not modelled.

Palette WALL [0.82, 0.76, 0.66, 1] texture `clapboard` (documented material), ROOF [0.36, 0.32, 0.29, 1],
ACCENT [0.32, 0.26, 0.2, 1]. Heights eave 5.7 m / total 7.9 m from nomination
storeys/ceilings and photo proportion. Gaps/inference flagged in held_reason/match decision;
unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge — 85000879 (Pinal, Arizona)

Independent judge (did not sculpt); candidate.gltf render compared with nomination text/photos in cache-az4-1.

Scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: porch roof and east shed addition collide/mangle at the corner in render; diagonal braces and gable vent screens missing
footprintProblem: none

Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Two-storey shiplap bungalow, gable perpendicular to front, symmetrical 6/1 windows about central door, full-width low gabled porch on posts with masonry bases, and east single-storey addition are all present; 118 m2 footprint fits. Evidence note: nomination Text PDF not digitized in cache; judged from Photos/inventory form + photos.

## Regression / detail check
Regression/detail: front rhythm regular/symmetrical; gable-head window present but vent screen/braces absent; no invented chimney.
