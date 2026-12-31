---
nrhp_ref: '90000900'
name: Ritchie Grocery Building
state: arkansas
county: miller
city: Texarkana
address: Jct. of Front and Olive Sts.
gers_id: 2e49e6ce-995e-4a5d-a85e-7548c2d7f02b
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.04173518
lat: 33.42112406
eave_height_m: 9.0
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000900.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000900.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000900
sculpt: sculpt.py
anchor:
  lon: -94.04173518
  lat: 33.42112406
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000600000022664007a78257c0502d6c17e4b5404061606754aa8257c0398485eeedb54040838362d0ae8257c0a05b9ebde9b5404077a79608af8257c083b8bc83e9b540402b8c88bdab8257c0ed5ffeafdfb5404022664007a78257c0502d6c17e4b54040
  bbox:
  - -94.0419332
  - 33.4208889
  - -94.0414446
  - 33.4213236
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.0
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.0
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90000900 — Ritchie Grocery Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photo sheets in Text PDF viewed; Photos PDF placeholder)

1905 two-story Romanesque Revival brick grocery/warehouse, roughly square plan, flat built-up roof behind brick parapet, dentillated metal cornice, east front central projecting bay with double-leaf cargo door + arched transom and three arched upper windows, paired arched windows symmetrically around it, south elevation four arched cargo entries + eleven arched upper windows, north compound arched windows, west blank, metal awning/loading dock south+east, three concrete chimneys, elevator penthouse. Section 7 read; photo sheets viewed are interior (exterior from text).

## Match decision

Chosen GERS `2e49e6ce-995e-4a5d-a85e-7548c2d7f02b` v3, score 39.0, dist 1.0 m,
area 1164.8 m², sources OpenStreetMap, Microsoft ML Buildings.
score 39.0 dist 1.0m area 1164.8m2, margin 25.3; identity high. Footprint extents larger than square plan (awning/dock merged) - main block inset, flagged merged.
Anchor = footprint ring vertex-mean (-94.04173518, 33.42112406), never the NRHP point
(-94.04144815099994, 33.42101138100003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 38.7×31.0 m extents on footprint axes
   (u at -60°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 9.0 m / total 9.8 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary checked where identity was ambiguous (no panoramas within
150 m) or not needed where NPS text/photos were sufficient.

## Judge reviews

# Judge — 90000900 (Miller County, Arkansas)

Independent judge (not sculptor). Evidence: nomination Section 7 in cache-miller-a/b (Photos PDF is placeholder PNG; photo sheets in Text PDF where digitized; 100009342/100011830 nomination not digitized), README match/evidence, render of candidate.gltf via pipeline/render_gltf_png.py. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 2/2/2/2/2 = 2.00
Verdict: HELD
Largest discrepancy: arched windows/entries float detached below and beside walls; roof reads hipped, not flat behind parapet
footprintProblem: merged

Identity: high identity dist 1.0m score 39; footprint merged.
Critique: Romanesque arched rhythm attempted but geometry placement is broken; dentillated cornice, cargo doors, awning/dock and penthouse not coherent. Footprint merges awning/dock.
Regression/detail check: window regularity and silhouette checked against Section 7 (dormers, chimneys, turret/spire vs finial, signage/inscription, porch columns); defects above are placement/legibility, not added complexity. No sculpt.py edited.
