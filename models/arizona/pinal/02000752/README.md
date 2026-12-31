---
nrhp_ref: '02000752'
name: Wilbur, Walter, House
state: arizona
county: pinal
city: Casa Grande
address: 904 E. Eighth St.
gers_id: bbf40977-c797-4a6b-a3e7-8f3f17c3334e
overture_version: 1
status: finished
held_reason: null
lon: -111.74290292
lat: 32.8807323
eave_height_m: 3.8
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000752.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000752.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000752
sculpt: sculpt.py
anchor:
  lon: -111.74290292
  lat: 32.8807323
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f00000082dec0898def5bc0d5642195bd704040173fd7088eef5bc0fee3ce96bd7040405e1c4b0e8eef5bc0e30ade46b9704040718d74ab8cef5bc0fb4cac42b9704040dccd9daa8cef5bc0ad399be9b970404001964b998aef5bc0063de5e2b9704040a17609988aef5bc0299dfea2ba704040d7bd158989ef5bc0d69ea39fba704040ae3e688789ef5bc0e7a7380ebc704040d7755e198aef5bc0a6e6bc10bc704040adf6b0178aef5bc08d429259bd7040400cf9b1938bef5bc00ac09a5ebd7040407739db928bef5bc010abe408be704040b87e55898def5bc0b7a79a0fbe70404082dec0898def5bc0d5642195bd704040
  bbox:
  - -111.7430454
  - 32.8806537
  - -111.7427691
  - 32.8808002
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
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

# 02000752 — Wilbur, Walter, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Walter Wilbur House: 1939 Pueblo Revival wood-frame stucco, flat parapet roofs with canales, wings at different parapet heights suggesting terraced levels, complex additive plan with seven front divisions, recessed red-tile entry porch with corbelled wood posts, low stucco wall and tiled floor, corbelled posts at carport, steel casement/fixed divided-light windows with concrete sills. Photo: low white terraced wings, tile porch centre. Carport not separately legible in footprint - posts only at porch, flagged.

## Match decision

Chosen GERS `bbf40977-c797-4a6b-a3e7-8f3f17c3334e` v1, score 90.0, dist 0.0 m,
area 316.5 m², sources OpenStreetMap, USGS Lidar.
score 90.0 point-in-footprint, area 316.5m2; margin 85.3. Complex polygon decomposed into three terraced wings at stepped parapet heights.
Next candidate: 76c7e7da-10bb-4bca-aefb-9ba92fe46137 score 4.7 dist 35.3 m area 261.7 m².
Identity: identity confident.
Anchor = footprint ring vertex-mean (-111.74290292, 32.8807323), never the NRHP point [-111.74300532199999, 32.88071339600003].

## Model / stages / palette / heights

1. Massing: footprint decomposed into its actual rectangles/polygon on footprint
   axes (u at 89.5°), roof form per nomination; cross-gables kept separate where documented.
2. Openings/features: bay rhythm, doors/windows only on modelled walls; porches
   attached to those walls; defining porch/arch/tower/parapet features modelled legibly.
3. Refinement: parapet/coping/bands, documented chimneys only (none invented),
   brackets/canales/railings as documented; lettering not modelled.

Palette WALL [0.93, 0.9, 0.84] texture stucco, ROOF [0.62, 0.28, 0.18], ACCENT [0.15, 0.18, 0.2]
— chosen to read as the documented material, not generic tan.
Heights eave 3.8 m / total 4.6 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason, evidence and match
decision; unseen elevations follow the documented rhythm. Mapillary not used —
NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 02000752 (Pinal, tranche az4-0)

Judge did not sculpt this model. Evidence: nomination Section 7 and Photos PDF from cache-az4-0, candidate.gltf rendered with pipeline/render_gltf_png.py, sculpt.py palette/features checked directly (renderer may view fronts from behind and shades walls tan; that was not scored as material).

Scores: 4/3.5/3.5/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: seven front divisions and corbelled carport posts are not legible; openings are generic and flat-roof caps render near-black
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
1939 Pueblo Revival stucco house: complex additive plan, wings at different parapet heights, flat parapets with canales, recessed red-tile entry porch with corbelled posts, low wall and tiled floor, steel divided-light windows with concrete sills. Model's three terraced wings at stepped heights, tile porch, low wall, corbel brackets and canales match photo/Section 7 well. Carport posts flagged missing in README; divided-light/sill detail absent. Footprint point-in-polygon 316.5 m2, identity confident. Palette cream stucco/red tile in sculpt.py; renderer shows rear terraces, porch occluded.

## Regression / detail check
No regression; stage-3 canales/brackets documented. Windows regular; no invented chimney/signage.
